# Make Operations Idempotent

Design every state-changing operation (a command, an order, a lifecycle step, a processing loop) to converge to the correct state however many times it runs and wherever the previous run stopped.

**Why:** Anything scheduled or retried will run twice and will be killed mid-run: a timer fires during a restart, a lane is reaped, a host runs out of memory. An operation that replays its intent instead of reading the state duplicates work or corrupts it.

**Pattern:**
- Derive each step from the state that exists, not from what the previous run meant to do. Read the current state, compare it to the goal, and apply only the difference.
- Anything a run leaves behind (a lock, a temporary file, a half-written record, a claimed job) must be recognizable as stale by the next run, by evidence that holds wherever the previous run could have stopped: a pid that is checked to exist, a timestamp with a stated age, a marker written last.
- Write to a temporary path and rename it into place, so a reader never sees half a file.

The test: what happens if this runs twice? What if the previous run crashed at every possible point? If the answer depends on what was left behind, add a reconciliation step.
