# Separate Before Serializing Shared State

When concurrent actors (lanes, subagents, orders, workers) might write the same file, branch, key or object, first ask whether they need one shared object or are publishing independent facts.

**Why:** Locks and "only one at a time" instructions fail under crashes and retries, and instructions are not concurrency control. Removing the sharing removes the race; serializing only hides it until the lock leaks.

**Pattern:**
- Default to giving each actor its own file, key, branch, worktree or state directory, and merge only where the state is read.
- Two workers writing their own field into one `state.json` is still shared mutation. So are two lanes committing to one branch.
- Only when one shared write target is a real invariant, serialize access structurally: a lockfile with a stale check, a single writer, sequential phases, compare-and-swap.

"We need a lock" is a smell to check first: ask what the actors would publish if each had its own place to write.
