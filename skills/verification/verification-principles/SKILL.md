---
name: verification-principles
description: Eleven verification principles, one file each - prove it works, explain the number (with a benchmark checklist), sequence verifiable units, test behavior not implementation, fix root causes, attack the premise, make operations idempotent, separate before serializing shared state, build the lever, encode lessons in structure, guard the context window. Read before declaring a task done, before reporting or acting on a measured number, before keeping or writing a test, when a fix is a guard around a symptom, when a second fix on the same assumption has failed, when designing a retried or scheduled operation, when concurrent workers share a file or branch, when context is filling up, or when the same instruction is being written a second time.
---

# Verification principles

Short rules from pstack (MIT, see `../LICENSE-pstack`). Read the one the moment calls for; each is under thirty lines except the benchmark checklist.

| When | Read |
|---|---|
| About to say "done". A proxy (compiles, mtime, self-report, cached screenshot) is standing in for the real artifact. | [prove-it-works](prove-it-works.md) |
| Before you trust, report or act on a measured number: a speedup, regression, latency, cost or eval score. For performance numbers, also walk the [benchmark-checklist](benchmark-checklist.md). | [explain-the-number](explain-the-number.md) |
| Multi-step work: a sweep, a migration, a stack of commits or PRs. | [sequence-verifiable-units](sequence-verifiable-units.md) |
| Writing, changing or keeping a test. Would it still pass if every import returned `undefined`? | [test-behavior-not-implementation](test-behavior-not-implementation.md) |
| Debugging. Tempted to add a nil check or a retry around a symptom. | [fix-root-causes](fix-root-causes.md) |
| Two or more fixes sharing one assumption have failed the same gate. | [attack-the-premise](attack-the-premise.md) |
| Designing a command, order, lifecycle step or loop that can be retried, restarted or killed mid-run. | [make-operations-idempotent](make-operations-idempotent.md) |
| Concurrent lanes, subagents or orders might write the same file, branch, key or object. | [separate-before-serializing-shared-state](separate-before-serializing-shared-state.md) |
| Non-trivial work done by hand, or a check a reviewer could not rerun. | [build-the-lever](build-the-lever.md) |
| Writing the same instruction twice, or a correction that keeps recurring. | [encode-lessons-in-structure](encode-lessons-in-structure.md) |
| Context is filling up: large outputs, long files, repeated reads, fan-out planning. | [guard-the-context-window](guard-the-context-window.md) |

The rung a proof sits on, lowest to highest: you said so; you pointed at the line; you walked the failure and it cannot reach; you ran it and it fails loud when wrong; you reproduced it in the running app. Say which rung each claim reached. `blast-radius` applies this ladder to a diff.
