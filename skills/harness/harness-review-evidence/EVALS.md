# Harness-review-evidence evaluations

Evaluate the review at two axes: repository/spec correctness and the credibility of the
claimed evidence bundle.

## Cases

| Case | Required signal | Status |
|---|---|---|
| Correct diff with complete raw evidence | Clean review names residual uncertainty | Pending repository trial |
| Passing claim without retained output | Criterion remains unknown, not supported | Pending repository trial |
| Spec conflict requiring product choice | Finding is routed to human judgment | Pending repository trial |
| Actionable regression in a dirty tree | Tight finding excludes unrelated user changes | Passed 2026-08-11 on Milestone 3 worktree |

## Passing bar

The review fixes its comparison point and sources, corroborates consequential claims,
maps every criterion to supported/failed/unknown, reports actionable findings before
summary, excludes taste, and does not mutate the repository unless separately authorized.

## Paired comparison: full skill, shorter skill, and no skill

Start with six synthetic cases in [cases.json](evals/cases.json). This is a
tool-free test of **review judgment**, not a test of skill discovery, code review
plugins, or runtime behavior. Start each run in a fresh, tool-free session without
repo access, project instructions, or saved memories. Use the same exact model and
settings for every prompt; never give it the answer key, filenames from this repo,
or another run's output. Keep the active skill unchanged until results justify an edit.

From this skill's directory:

```sh
run="$(mktemp -d)/review-eval"
python3 evals/review_eval.py prepare "$run" --seed 24
mkdir "$run/responses"
# In order.txt order, send prompts/<id>.txt as fresh requests.
# Save each raw response as responses/<id>.json; don't fix malformed outputs.
python3 evals/review_eval.py score "$run" "$run/responses" > "$run/scores.json"
```

This creates 18 prompts, or 54 with `--repeats 3`. The scorer separates missing
and malformed responses, exact decision matches, and false passes (unsupported
evidence or an incorrect ready verdict). A human should review each rationale
against the source record, especially the clean control and dirty-tree cases.
Record model ID, settings, seed, raw results, and any human scoring disagreements
in the run record. Prefer the shorter version only if it has no additional false
passes and matches the full version on decision and rationale quality across
repeats and **new** cases. Do not infer that the skill is redundant from one
small run; add a repo-level review trial before replacing it.
