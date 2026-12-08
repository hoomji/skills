# Guard the Context Window

Treat the main thread's context as the scarcest resource in long work. Route bulk to subagents and files; keep summaries, not raw payloads, in the thread that makes decisions.

**Why:** Context overflow degrades reasoning, forces compaction that drops detail you needed, and stalls progress. A coordinator that read every log line has no room left to decide.

**Pattern:**
- **Size phases and cap scope.** Limit files per phase and set a turn budget before a sweep starts.
- **Read narrowly.** Use offsets, `grep -n`, `head`, `--jq` and column selection instead of whole files and full JSON. Re-reading a file you already read is waste unless it changed.
- **Fan out reads, keep conclusions.** Wide searches, log digs and multi-file audits go to a subagent or a lane that returns a short answer with file:line evidence.
- **Write bulk to disk.** Large outputs go to a file in the scratchpad or a run directory; the thread keeps the path and the three lines that matter.
- **Carry state in a ledger, not in memory.** Long or unattended work records progress in a file (`show-me-your-work`) so a compaction or a fresh session can resume from it.
