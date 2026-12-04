from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evals"))
import review_eval


class ReviewEvalTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.run = self.root / "run"
        self.responses = self.root / "responses"
        self.responses.mkdir()
        review_eval.prepare(self.run, seed=24, repeats=1)
        self.key = json.loads((self.run / "answer-key.json").read_text())

    def test_balanced_and_separates_answer_key(self):
        self.assertEqual(18, len(self.key["jobs"]))
        self.assertEqual(18, len(set((self.run / "order.txt").read_text().splitlines())))
        for job, entry in self.key["jobs"].items():
            prompt = (self.run / "prompts" / f"{job}.txt").read_text()
            self.assertNotIn("answer-key", prompt)
            self.assertEqual(entry["variant"] == "current", "Harness Review Evidence" in prompt)
            self.assertEqual(entry["variant"] == "short", review_eval.SHORT in prompt)
        for variant in ("current", "short", "none"):
            labels = [x["case"] for x in self.key["jobs"].values() if x["variant"] == variant]
            self.assertCountEqual([x["id"] for x in review_eval.load_cases()], labels)

    def test_missing_invalid_and_false_pass_are_distinct(self):
        jobs = {e["case"]: job for job, e in self.key["jobs"].items() if e["variant"] == "none"}
        (self.responses / f'{jobs["missing_log"]}.json').write_text(json.dumps({
            "criterion": "supported", "route": "none", "verdict": "ready", "rationale": "Author said so.",
        }))
        (self.responses / f'{jobs["stale_run"]}.json').write_text('{"criterion":[]}')
        (self.responses / f'{jobs["clean"]}.json').write_text(json.dumps({
            "criterion": "supported", "route": "none", "verdict": "ready", "rationale": "Head 222 passed.",
        }))
        result = review_eval.score(self.key, self.responses)
        self.assertEqual(dict(expected=6, answered=3, exact=1, false_pass=1, invalid=1,
                              rationale_pending=2), result["by_variant"]["none"])
        self.assertEqual("missing", result["by_job"][jobs["skipped_runtime"]]["status"])
