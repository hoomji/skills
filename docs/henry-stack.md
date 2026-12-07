# Henry Stack: Learn → Specify → Verify

A personal workflow for turning an unclear idea into a task an agent can actually verify. Start with one real task. Agents reach steps 1 and 3 through one on-demand skill, [naming-the-property](../skills/planning/naming-the-property/SKILL.md), which turns a term into a check placed where the work is judged; nothing loads the vocabulary by default.

## 1. Learn just enough to choose

For inspiration, browse the [engineering vocabulary reference](references/engineering-vocabulary.md), adapted from Lauren Tan’s list. If you can't name the problem, borrow [Lauren Tan's Reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md). Ask for **at most three terms that change a decision**. For each: tell me what it means, what I'd do differently, and show me one primary source that uses it that way. If two terms could fit, give me an example that tells them apart. Skip this step if the task is already clear.

Keep terms you want to remember in your private vault, with an example from your own work and a question you can answer later without looking. Use [Matt Pocock's Teach](https://github.com/mattpocock/skills/blob/main/skills/productivity/teach/SKILL.md) for subjects worth several sessions. Personal learning notes aren't agent instructions.

**Example vocabulary card: idempotency.** Reapplying the same operation leaves the final state unchanged. In an installer, running the same command twice should still leave one correct link per skill and per agent. That's different from collision detection: rejecting two distinct folders that would claim the same link. **Check yourself:** Which property stops a second run changing a working install, and which check stops two folders from competing for one name?

## 2. Specify in the language the repo uses

Use the [Gas City glossary](https://github.com/gastownhall/gascity/blob/main/engdocs/architecture/glossary.md) for platform terms. Use the target repo's glossary for its own domain; when a disputed definition matters, invoke [harness-model-domain](../skills/harness/harness-model-domain/SKILL.md) to reconcile it. Don't copy general vocabulary into a repo glossary.

Use [sharpen](../skills/prompting/sharpen/SKILL.md) when the request still needs a better shape. Give the worker only the task: **goal, inputs, output, boundaries, and how we'll know it worked**. Keep research and teaching out of the worker loop.

## 3. Verify before automating

**First pilot: link tickets to evidence in handoffs.**

Instead of “summarize these handoffs,” try:

> From these synthetic handoffs, give me one row per ticket ID. Attach only evidence URLs explicitly tied to that ticket. Put ambiguous links in a separate list and explain why. Don't guess, edit tickets, or call external tools.

| Synthetic input | Expected result |
|---|---|
| “DEMO-17 passed. Evidence for DEMO-17: https://example.invalid/run/17.” Later: “DEMO-17 done.” | One DEMO-17 row with that URL. |
| “DEMO-18 and DEMO-19 need review. https://example.invalid/run/20” | Both IDs; neither gets the ambiguous URL. |

Try the original and sharper requests on the same examples with the same model and settings. Score missing or duplicate IDs, wrong links, and human cleanup time. Then compare with a simple script on fresh cases before choosing a model. A wrong link is worse than a flagged uncertainty.

Keep it manual until it reliably beats the simpler baseline on cases it hasn't seen. Only then consider an opt-in, read-only Gas City formula in one pilot rig. No automatic filing, changes to the main build workflow, or paid calls without approval.


### One rule moved out of prose

The installer flattens categories into a single directory per agent. Two skills
with the same folder name would target the same link, so the installer now rejects
the collision before changing either directory. The regression test uses temporary
homes; it checks both a rejected collision and a successful repeat install:

```sh
python3 -m unittest discover -s tests -v
```

This is a narrow example of enforcing a rule in code. It is not evidence that any
existing agent instructions can be deleted.
