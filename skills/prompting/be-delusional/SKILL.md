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

## More examples

- **Less data on first load.** `/be-delusional can the thread view load 80% fewer bytes?`
  Compare baseline and candidate on the same small, busy, and long fixtures.
  Record total and worst-case bytes; replay initial open and expanding details
  with the same checks. Don't count moving the same bytes to another request on
  the initial path as a win. Adapted from [Theo's T3 Code experiment](https://www.youtube.com/watch?v=DkNUoPbqdQ4&t=481s)
  and [Philipp Schmid's benchmark-first template](https://x.com/_philschmid/status/2128516609539231818).
- **Remove code without removing behavior.** `/be-delusional cut the duplication behind one user flow in half`
  Pick one flow and identify which branches do the same work. Preserve existing
  regression tests and compare recordings of the affected paths before and after.
  Keep the smallest useful consolidation; report the shortfall rather than
  deleting working behavior to hit a count. Adapted from [Iheanyi Ekechukwu's experiment](https://teapaw.org/kwuchu/status/2127211762265321517).

## Three examples from Lauren Tan's original post

- “make this 100x faster”
- “delete half the codebase without breaking anything”
- “turn every bug we've ever fixed into a property test”

These are starting asks, not proof of success. Use the brief template above to
add a baseline, what must not regress, and a way to verify the result.

Inspired by [Lauren Tan's stretch-goal post](https://x.com/poteto/status/2126754224843473374)
and [her follow-up on empirical evidence](https://x.com/poteto/status/2127183911050690606).
