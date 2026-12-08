# Attack the Premise

When two or more fixes that share one premise have failed the same gate, suspect the premise, not the fixes.

**Why:** Each new fix on a false premise costs a full round (a lane, a CI run, a review) and fails the same way. The third fix is cheaper as a test of the assumption than as another patch.

**Pattern:**
- Write the premise down: the one sentence every failed fix assumed ("the test is flaky", "the lane never got the brief", "the cache key is stable").
- Test it before the next fix. Find an observation that would come out differently if the premise were false, and make it. Look at how the failures are distributed, not only at how large they are.
- If the evidence contradicts the premise, look for what the failures share that it did not predict. If one part always lands on the losing side, change what puts it there instead of adding a mechanism that cleans up after it.

Do not start the next fix before the premise is written down and tested. A fix round that repeats a red after two tries is this situation by definition.
