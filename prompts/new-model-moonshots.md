# New-model moonshots

When a new model might expand what's possible, rerun a task the old model couldn't solve and give the new one a problem you wouldn't normally assign. This is an opt-in prompt pack, not an automatic job or permission to ship changes.

## Ask for the impossible first

Pick a prompt verbatim. Don't shrink the goal to fit an hour or prescribe a solution. Ask which assumption must stop being true for the target to be reachable. Keep the best architecture idea even if the only thing you can afford today is a small experiment.

If you want a brief rather than implementation, use [`/be-delusional`](../skills/prompting/be-delusional/SKILL.md) in Claude Code or `$be-delusional` in Codex. For the broadest first pass, paste the raw challenge before invoking the skill: ask for a redesign that could hit the full target, then use the skill to choose the first experiment. The timebox constrains the experiment, not the ambition. Use `/sharpen` once there's a direction to hand off.

## Headliners

### A. Make this 1000x faster

> Make this 1000x faster. Pick one important end-to-end workflow and show me how it could be three orders of magnitude faster. Assume the current architecture might be the problem. What work could disappear entirely? Compare radically different approaches: doing work before it's needed, updating only what changed, changing the representation, or avoiding whole round trips. Include the most radical compatible option, even if it can't be prototyped today. Quantify what would have to be true for it to reach 1000x, including anything it moves to another machine or another time. Then design the smallest test that could prove or kill the idea.

Measure the **same workflow** on representative inputs. Separate cold and warm results; count any work moved to preparation, later requests, or another system. Hold output correctness, freshness and relevant user-visible behavior constant. Report the measured multiplier separately from any modeled ceiling. A faster helper is not a faster app.

### B. Make CI 100x faster

> Make CI 100x faster. Start from the time between pushing a change and getting a merge-grade verdict on that exact commit. Don't assume CI has to rebuild or rerun everything in the same place every time. Look for a way to make most of today's computation unnecessary, for example by computing only what changed or reusing results for identical, fully tracked inputs. Show the most radical design that makes 100x plausible, then sketch a shadow trial that compares it with the current full gate without changing branch protection.

Report **push-to-required-verdict wall time**, queue time, runner-minutes and any cost shifted elsewhere. Test representative changes, broad invalidation, cold caches and known failing fixtures on the same commits. Keep required checks and their behavior intact: skipped tests, stale results, retry masking and a faster non-blocking preview do not count as a faster merge gate. If the design can hit 100x only on some changes, name that slice and show how it falls back to the full gate. Keep shadow verdicts non-blocking.

## Repeatable release-day challenges

| Challenge | Copyable prompt | Evidence to require |
| --- | --- | --- |
| Replay a failure | Solve [task] from the original pre-fix commit. Do not read the eventual fix or previous agent transcript. | Same acceptance checks, independently graded. Keep this case fixed across releases. |
| Find the 10x workflow | Make [workflow] 10x faster by eliminating work, not tweaking every slow function. Show the biggest honest win. | Same inputs, outputs, coverage and execution conditions. |
| Retire recurring bugs | Take five fixed bugs in [subsystem]. Turn the recurring rules they broke into property tests where appropriate; use targeted regressions for the rest. | Tests fail on a known-bad version and pass on the repaired one. |
| Delete complexity | Cut the implementation paths behind [behavior] in half. Remove an unnecessary concept or merge duplicate logic without dropping a public behavior. | Before/after behavior matrix; count the code and dependencies actually removed, not moved. |
| Expose hidden invariants | Name three rules [workflow] relies on but never checks. Return a reproducible counterexample, a bounded check, or a clear account of what's still unproven. | Record the state space or fixture limits. No claim of formal proof from ordinary test coverage. |
| Shrink first load | Make [screen] useful with 80% fewer startup bytes. Preserve the content and first meaningful interaction. | Capture initial and follow-up traffic, including anything moved ahead of the first useful interaction. |
| Recover cleanly | Make [job] resume after interruption without losing work or applying it twice. | Local restart and replay fixtures; verify final state and side-effect counts. |
| Cut cost per correct result | Halve the cost of [bookkeeping job]. Compare a script, a cheap model and the current baseline. | Same labeled inputs; count false matches, abstentions, spend and human cleanup. |
| Make one decision obvious | Cut time to answer [user question] by 80% without more wrong or missed answers. | Same saved snapshots, labeled outcomes, and time to a correct decision. |
| Trim agent instructions | Cut [skill] in half without making the agent worse. Run full, short and no-skill variants on held-out cases. | Blind scoring; count missed evidence, false alarms, instruction tokens and review effort. |

## Compare the models, not the setups

1. **One replay and one moonshot to start.** Pin the commit and the fixtures. Use separate clean worktrees and sessions, the same prompt, tools and permissions, and a comparable time or spend cap. Record model IDs, reasoning settings, date and harness version. Keep historical fixes, labels and other runs out of the model's context.
2. **Separate candidates from results.** Record the hypothesis, measured baseline, observed change, raw measurements and links to evidence. Repeat noisy measurements. Use **pass / miss / inconclusive** for the requested target; a useful improvement can still be a miss. Report the best architecture idea even if the first experiment fails.
3. **Grade for real utility.** Track verified outcome, regressions, elapsed time, compute/API cost and manual cleanup. If the newer model looks better, rerun one important case before promoting its result. Choose one verified change for a reviewable PR; do not combine every proposed redesign. No live changes, paid runs or merges are implied by this document.

### Hoppy City starting point

Replay the original **speed up CI 10x** challenge on the pre-fix commit with the same harness. Run **Make CI 100x faster** separately against today's gate so the old improvement gets counted only once. For a different test of the model, start with old task-ordering bugs and fixture-backed regression checks.

## Sources

- [Lauren Tan's original stretch-goal post](https://x.com/poteto/status/2126754224843473374) and [follow-up on empirical evidence](https://x.com/poteto/status/2127183911050690606).
- [Theo's 10x app-speed post](https://x.com/theo/status/2128588585012257115) and [T3 Code walkthrough](https://www.youtube.com/watch?v=DkNUoPbqdQ4&t=481s).
- [Theo on retrying jobs older models failed](https://www.youtube.com/watch?v=iBrAWpjXNxs&t=515s).

The two headliners and the prompts above are adaptations for this repo, not quoted prompts or claims that these speedups have been achieved.
