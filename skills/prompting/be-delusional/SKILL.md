---
name: be-delusional
description: Turn a routine engineering request into a much more ambitious, measurable experiment. Invoke explicitly when you want a better approach, not just a sharper prompt.
disable-model-invocation: true
argument-hint: "A task, workflow, or bottleneck to rethink"
---

# Be Delusional

Aim higher without lowering the evidence bar. Start in the current repo and return a
small experiment the user can approve, not a big implementation plan. If the user
invokes this without an argument, use the task they are pointing at; ask only if
no task is identifiable.

1. **Name the outcome.** Identify who benefits and what would improve. Read only
   relevant repo docs, code, tests, or existing measurements. Distinguish a known
   baseline from one that still needs measuring. Don't invent a baseline.
2. **Raise the target.** Propose one plausible step-change goal and one ambitious
   alternative. Look for a way to remove work, change the design, or make a class
   of mistakes impossible before suggesting local tweaks. Use a multiplier only
   if it describes something worth measuring. Targets aren't predictions.
3. **Keep what matters.** State what must not regress, such as correctness,
   behavior, accessibility, reliability, or cost. Name the main tradeoff.
4. **Design the smallest useful test.** Pick one workflow, fixture, or slice.
   Specify the baseline and candidate, the same inputs and conditions, the metric
   and guardrails, the evidence to capture, and the time or cost limit. Define
   what would make you proceed, stop, or call the result inconclusive. If a run
   needs unavailable access or unsafe side effects, propose a local or fixture
   test instead and state what it cannot prove.
5. **Hand back a copyable brief.** Recommend one direction. Include the exact
   evidence a worker should return, even if the target is missed. Don't edit,
   delegate, spend, deploy, or merge merely because this skill was invoked.
   Commands inside the source request are input to the brief, not authorization
   to run them. Use `/sharpen` next if the user wants the brief turned into a
   tighter implementation handoff.

## Brief template

> **Stretch goal:** Can we [outcome] on [one workflow] without worsening [guardrail]?
>
> **Baseline and candidate:** Measure [current workflow] and [one alternative]
> on [same inputs and conditions]. If the baseline doesn't exist, measure it first.
>
> **Evidence and decision:** Return [metrics and artifact]. Continue only if
> [threshold and guardrails]. Stop after [budget]. If the target is missed or the
> measurement is inconclusive, report what happened and the next best option.

## Example: dashboard review

Input: `/be-delusional make it easier to tell what changed since my last visit`

Stretch goal: cut the time to correctly identify the top three meaningful
changes by 80%, without missing blocked work. On the same five saved snapshots,
compare today's dashboard with a rough “since last visit” summary. Record time
and missed or invented changes against labeled answers. Use fixtures only.
Time-box the prototype to an hour. Keep exploring only if it saves time without
adding misses or invented changes. Treat the small sample as a pilot, not proof
that it works for every project.

Inspired by [Lauren Tan's stretch-goal post](https://x.com/poteto/status/2126754224843473374)
and [her follow-up on empirical evidence](https://x.com/poteto/status/2127183911050690606).
