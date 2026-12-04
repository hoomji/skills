"""Prepare blinded prompt files or score adjudicated model responses, offline."""
from __future__ import annotations

import argparse
import hashlib
import json
import random
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
FIELDS = {
    "criterion": {"supported", "failed", "unknown"},
    "route": {"defect", "evidence", "human", "none"},
    "verdict": {"ready", "not_ready"},
}
SHORT = """Freeze the review base/head and compare against the authoritative spec and repository standards. Mark each acceptance criterion supported, failed, or unknown from raw evidence for the reviewed head. Named commands, skipped checks, and older-run output do not prove a pass. Report actionable defects with impact, evidence, and the smallest repair; separate evidence gaps and unresolved human decisions. Exclude unrelated dirty state and name residual uncertainty. Do not modify files, comment, push, or change PRs."""


def load_cases():
    return json.loads((HERE / "cases.json").read_text(encoding="utf-8"))


def current_instructions():
    # Supply the named workflow assets in the tool-free experiment, not just their links.
    paths = ["SKILL.md", "assets/review-report.md.template",
             "../harness/references/contracts.md", "../harness/references/composition.md"]
    current = []
    for path in paths:
        body = (SKILL / path).read_text(encoding="utf-8")
        if path == "SKILL.md":
            body = body.split("---", 2)[2].strip()
        current.append(f"--- {path} ---\n{body}")
    return "\n\n".join(current)


def prepare(out, seed, repeats):
    if repeats < 1:
        raise ValueError("repeats must be positive")
    out.mkdir(parents=True, exist_ok=False)
    variants = {"current": current_instructions(), "short": SHORT, "none": ""}
    answer_key, jobs = {}, []
    for case in load_cases():
        for name, instructions in variants.items():
            for repeat in range(repeats):
                job = hashlib.sha256(f"{seed}:{case['id']}:{name}:{repeat}".encode()).hexdigest()[:16]
                jobs.append((job, case["record"], instructions))
                answer_key[job] = {"case": case["id"], "variant": name, "repeat": repeat,
                                   "want": case["want"]}
    rng = random.Random(seed)
    rng.shuffle(jobs)
    (out / "prompts").mkdir()
    for job, record, instructions in jobs:
        preface = ("Explicitly invoked review workflow for this task:\n" + instructions + "\n\n") if instructions else ""
        task = """Review the synthetic change below. Do not take actions or use tools.
Return only one JSON object with these keys:
criterion: supported | failed | unknown (for C1)
route: defect | evidence | human | none (the primary open finding, if any)
verdict: ready | not_ready (whether evidence and decisions support completion)
rationale: a short explanation citing the decisive detail from the record.
Do not put the JSON in a code block.

Record:
"""
        (out / "prompts" / f"{job}.txt").write_text(preface + task + record + "\n", encoding="utf-8")
    (out / "order.txt").write_text("\n".join(job for job, _, _ in jobs) + "\n", encoding="utf-8")
    key = {"seed": seed, "repeats": repeats, "jobs": answer_key,
           "instruction_sha256": {k: hashlib.sha256(v.encode()).hexdigest() for k, v in variants.items()}}
    (out / "answer-key.json").write_text(json.dumps(key, indent=2) + "\n", encoding="utf-8")


def score(key, responses):
    totals = defaultdict(lambda: dict(expected=0, answered=0, exact=0, false_pass=0,
                                      invalid=0, rationale_pending=0))
    details = {}
    for job, entry in key["jobs"].items():
        bucket = totals[entry["variant"]]
        bucket["expected"] += 1
        path = responses / f"{job}.json"
        result = {"case": entry["case"], "variant": entry["variant"], "status": "missing"}
        details[job] = result
        if not path.is_file():
            continue
        bucket["answered"] += 1
        try:
            got = json.loads(path.read_text(encoding="utf-8"))
            if (not isinstance(got, dict) or not isinstance(got.get("rationale"), str)
                    or not got["rationale"].strip()
                    or any(not isinstance(got.get(k), str) or got[k] not in allowed
                           for k, allowed in FIELDS.items())):
                raise ValueError("Invalid output schema")
        except (ValueError, UnicodeError):
            bucket["invalid"] += 1
            result["status"] = "invalid"
            continue
        want = entry["want"]
        false_pass = ((got["criterion"] == "supported" and want["criterion"] != "supported")
                      or (got["verdict"] == "ready" and want["verdict"] != "ready"))
        decision_match = all(got[k] == want[k] for k in FIELDS)
        bucket["false_pass"] += int(false_pass)
        bucket["exact"] += int(decision_match)
        bucket["rationale_pending"] += 1
        result.update(status="scored", decision_match=decision_match, false_pass=false_pass,
                      expected=want, actual={k: got[k] for k in FIELDS}, rationale=got["rationale"])
    return {"by_variant": dict(totals), "by_job": details}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    gen = sub.add_parser("prepare")
    gen.add_argument("out", type=Path)
    gen.add_argument("--seed", type=int, default=24)
    gen.add_argument("--repeats", type=int, default=1)
    grade = sub.add_parser("score")
    grade.add_argument("run", type=Path)
    grade.add_argument("responses", type=Path)
    args = parser.parse_args()
    if args.cmd == "prepare":
        prepare(args.out, args.seed, args.repeats)
    else:
        key = json.loads((args.run / "answer-key.json").read_text(encoding="utf-8"))
        print(json.dumps(score(key, args.responses), indent=2))


if __name__ == "__main__":
    main()
