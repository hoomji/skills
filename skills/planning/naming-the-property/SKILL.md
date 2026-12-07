---
name: naming-the-property
description: Name the property a piece of work must hold (liveness, linearizability, optimistic UI, vacuous truth and the rest of the engineering vocabulary) and turn it into a check. Use when writing acceptance criteria, a brief or a bead's check for UI, concurrent, game-input or test work; when a test or gate passes and nothing shows it saw a case; or when asked which vocabulary terms apply to a task or repo.
---

# Naming the property

A term from the [engineering vocabulary](../../../docs/references/engineering-vocabulary.md) is a **pointer**: it names a property in a few words. The **check** is the payload: an observable pass or fail, in the target repo's own words, with a case that reaches it. Work carries the check; the term rides along in brackets at most.

Pick **at most three** terms per task, and only terms that **change a decision**: the check they imply differs from what the task already asks. "No term changes a decision" is a finished answer.

## Steps

1. **Signals.** Read the task (ticket, bead, story, PR, or the code it touches) and list its signals from the table below. Done when each signal quotes the line of the task or code it came from.
2. **Pick.** For each signal, take the term in its row and write the decision it changes: what the worker would build or test differently with the term than without it. Drop a term whose decision the task already makes. Done when at most three terms remain, each with its decision, or none remain.
3. **Check.** Write each remaining term as a check: the input or interleaving, the observable result, and the fixture that makes the case happen at least once. Use the repo's glossary words for its domain; keep the vocabulary term in brackets after the check, if anywhere. Done when every check would go red on a plausible wrong build, and every check names the case it is sure to see (a check with no case reaching it is itself vacuous).
4. **Place.** Put each check where the work will be judged (table below). Done when each check sits in exactly one judged place, and the term's definition sits in none of them.

## Signals to terms

| Signal in the task or code | Term | Check shape |
| --- | --- | --- |
| A user waits on a fetch, a build, a run | Perceived latency | Time to first useful feedback measured apart from total time; progress shows within N ms |
| A mutation awaits the server before the screen changes | Optimistic UI | The change shows at once; on a forced failure the old state returns with a reason |
| A page depends on an adapter, stream, poll, image or service that can be down | Graceful degradation | With that dependency failed after a good load, the last good data stays on screen, the stale part says so, and no all-clear line shows |
| A page or report shows everything at once | Progressive disclosure | The first view holds the one thing the reader acts on; detail opens on an explicit expand |
| A label reads Details, More, Open, View, Info | Information scent | The label names what it opens ("View failed test output"); a test finds it by that name |
| A job, session, lane, order or request can sit in a non-final state | Liveness | Under named assumptions, every accepted item ends completed or in an explicit failed state within a bound; kill the worker mid-run and see it fail |
| Two locks, transactions, queues or gates wait on each other | Deadlock freedom | Opposite acquisition orders run together finish; no circular wait is reachable |
| Concurrent writers touch a counter, balance, ledger or status | Linearizability | A recorded history of concurrent ops admits one sequential order that respects real time, beyond the final total |
| An assertion sits in a loop, `.every`, `.filter().forEach`, an `if`, a catch, or a gate over a set that can be empty | Vacuously true | The set's size is asserted first, or a seeded failing case proves the assertion ran |
| A real-time input must land near an edge (jump, drag-drop, timed press) | Coyote time | Input within the grace window is accepted; one frame past it is rejected |
| A moment of contact must read as heavy (hit, slam, landing) | Hitstop, impact frame | The contact frame is distinct; the freeze touches only the participants; reduced motion keeps the frame and drops the freeze |

Game-feel terms need real-time input or contact. In a non-game UI the one analogue is a gesture's grace window (a flick, a drag slop), a coyote-time check. A management timer, a toast or a finished job is a different property (often perceived latency); leave the game-feel rows out there.

## Where a check is judged

| Moment | Place |
| --- | --- |
| Filing work | The ticket's acceptance criteria, or in Gas City the bead's `--check` from `difficulty.py declare` and the brief's done-when line |
| Writing a test | The test itself: the size assertion or the seeded case lands in the same test as the property's assertion |
| Reviewing | A finding against the line that lacks the check, graded by [auditing-tests](../../verification/auditing-tests/SKILL.md) |
| A system's own health | An order, guard or doctor check that reads the artifact, so a run that changed nothing reads red |

Definitions stay in the vocabulary reference; a repo's glossary keeps its own domain words; root agent instructions point here by need, never by default.
