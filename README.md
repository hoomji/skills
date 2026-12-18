# skills

Personal agent skills for Claude Code and Codex.

## Setup

```bash
git clone git@github.com:hoomji/skills.git ~/Documents/VS/Github/skills
cd ~/Documents/VS/Github/skills
chmod +x install.sh
./install.sh
```

This symlinks the skills in `skills/` into `~/.claude/skills/` (Claude Code) and `~/.agents/skills/` (Codex).

Also install the Matt Pocock skills plugin (see below) — the engineering skills aren't vendored in this repo anymore, so `install.sh` alone won't provide them.

## Layout

```
skills/        ← agent skills, grouped into category folders (see below); each
                 skill is its own directory with a SKILL.md, install.sh links
                 it by that directory's basename regardless of nesting depth
prompts/       ← reusable one-off prompts (plain markdown, no frontmatter)
teachings/     ← course material and learning records
```

Category folders under `skills/`:

| Folder | What it groups |
|---|---|
| `harness/` | The harness engineering system — assessing, bootstrapping, and maintaining a repo's agent-readiness. |
| `issue-triage/` | Keeping GitHub issues/PRDs triaged and the agent work queue stocked. |
| `implementation/` | Getting a change written safely — checking what moved under the branch before building on it. |
| `review/` | PR review, stacking, and rescoping workflows. |
| `prompting/` | Sharpening prompts and standing up recurring routines. |
| `performance/` | Making a user journey faster: baseline, the measure/ship/judge loop, and the ratchet that holds the win. |
| `planning/` | Deciding what a plan is for before work is dispatched: the 80/20 cut and its close-out line, and the properties its checks must hold. |
| `lateral-thinking/` | Ideation techniques (SCAMPER, six hats, provocation, etc.) for stress-testing ideas. |
| `projects/` | Skills tied to one tool or project rather than a general workflow. |
| `verification/` | Proving a change works on the real artifact: a project-local verify skill and its feature map, its maintenance pass, a decision trail, blast radius, and the verification principles (from pstack, MIT). |

## SKILL.md standard

Every skill lives in its own directory under `skills/` and contains a `SKILL.md`
whose frontmatter follows this shape:

```markdown
---
name: my-skill                      # required — kebab-case, matches the directory name
description: One line — what it does # required — what it does + when to trigger it
  and when to use it.
disable-model-invocation: true      # optional — set for user-invoked (slash-only) skills
argument-hint: "What to pass in"    # optional — for slash skills that take an argument
---

# My Skill

Skill body…
```

Field order is `name`, `description`, `disable-model-invocation`, `argument-hint`.
Only `name` and `description` are required — omit the optional fields when they
don't apply (a model-invocable skill has neither; a slash skill that takes no
argument has `disable-model-invocation` but no `argument-hint`).

## Adding a new skill

```
skills/
  my-new-skill/        ← new directory
    SKILL.md           ← required (see standard above)
    assets/            ← optional supporting files
    scripts/           ← optional scripts
```

Run `./install.sh` again after adding a new skill to link it.

## Skills

### harness/

| Skill                              | Description                                                                                      |
|------------------------------------|--------------------------------------------------------------------------------------------------|
| [harness](skills/harness/harness/SKILL.md) | Route repository harness assessment, setup, operation, and maintenance work. |
| [harness-assess](skills/harness/harness-assess/SKILL.md) | Produce a read-only, evidence-backed baseline of repository agent readiness. |
| [harness-bootstrap](skills/harness/harness-bootstrap/SKILL.md) | Preview, validate, and narrowly group a minimum viable harness change set. |
| [harness-deepen](skills/harness/harness-deepen/SKILL.md) | Improve one harness capability plane for a real tracer workflow. |
| [harness-encode-invariant](skills/harness/harness-encode-invariant/SKILL.md) | Turn a repeated correction into a mechanical repository check. |
| [harness-expose-runtime](skills/harness/harness-expose-runtime/SKILL.md) | Make one runtime surface inspectable and verifiable by agents. |
| [harness-plan-work](skills/harness/harness-plan-work/SKILL.md) | Create a repository-grounded execution plan with evidence gates. |
| [harness-product-spec](skills/harness/harness-product-spec/SKILL.md) | Create and maintain repository-local product intent and acceptance contracts. |
| [harness-design-doc](skills/harness/harness-design-doc/SKILL.md) | Create and maintain indexed, verified design documentation without replacing ADRs. |
| [harness-model-domain](skills/harness/harness-model-domain/SKILL.md) | Maintain canonical repository domain language in GLOSSARY.md and glossary maps. |
| [harness-record-decision](skills/harness/harness-record-decision/SKILL.md) | Record and maintain consequential architecture decisions without rewriting history. |
| [harness-exec-plan](skills/harness/harness-exec-plan/SKILL.md) | Create and maintain self-contained living ExecPlans through evidence-backed completion. |
| [harness-reference](skills/harness/harness-reference/SKILL.md) | Curate durable external reference material in a repository knowledge store. |
| [harness-deliver-work](skills/harness/harness-deliver-work/SKILL.md) | Deliver a change through specialist implementation, verification, and review skills. |
| [harness-review-evidence](skills/harness/harness-review-evidence/SKILL.md) | Review a change against its spec, standards, and evidence bundle. |
| [harness-capture-learning](skills/harness/harness-capture-learning/SKILL.md) | Route repeated agent friction into the narrowest durable improvement. |
| [harness-garden](skills/harness/harness-garden/SKILL.md) | Find stale, conflicting, broken, or orphaned harness artifacts. |
| [harness-quality-report](skills/harness/harness-quality-report/SKILL.md) | Report harness capability levels, trends, regressions, and readiness. |

### issue-triage/

| Skill                              | Description                                                                                      |
|------------------------------------|--------------------------------------------------------------------------------------------------|
| [discovery-sweep](skills/issue-triage/discovery-sweep/SKILL.md) | Keep an agent work queue stocked — backpressure gate, lane sweep, agent-vs-human split, armed filing to a budget, ledger for memory. |
| [triaging-sandcastle-issues](skills/issue-triage/triaging-sandcastle-issues/SKILL.md) | Label unified-request GitHub issues ready-for-agent vs ready-for-human for the Sandcastle agent loop. |
| [salvage-sandcastle-run](skills/issue-triage/salvage-sandcastle-run/SKILL.md) | Close out a finished, killed, or stalled Sandcastle run — recover uncommitted work, reconcile rubber-stamped closures, get the branch green. |
| [has-pr-labelling](skills/issue-triage/has-pr-labelling/SKILL.md) | Label the issues an open PR already delivers, so a triage table separates picked-up work from untouched work. |
| [closing-completed-prds](skills/issue-triage/closing-completed-prds/SKILL.md) | Close the PRDs and SPECs whose implementation has actually landed, and label the ones still in flight. |

### implementation/

| Skill                              | Description                                                                                      |
|------------------------------------|--------------------------------------------------------------------------------------------------|
| [refreshing-the-base](skills/implementation/refreshing-the-base/SKILL.md) | Measure what moved on the integration branch since the branch was cut, and settle every counter-decision before writing code. |

### review/

| Skill                              | Description                                                                                      |
|------------------------------------|--------------------------------------------------------------------------------------------------|
| [unblock-pr](skills/review/unblock-pr/SKILL.md) | Address every unresolved review thread on a PR and get its CI green. |
| [rescoping-prs](skills/review/rescoping-prs/SKILL.md) | Cut a PR that has grown past its issue back to the commits that deliver it, and give the rest their own PRs. |
| [stacking-open-prs](skills/review/stacking-open-prs/SKILL.md) | Chain a repo's open PRs into GitHub stacks wherever one genuinely depends on another. |

### prompting/

| Skill                              | Description                                                                                      |
|------------------------------------|--------------------------------------------------------------------------------------------------|
| [repo-moonshots](skills/prompting/repo-moonshots/SKILL.md) | Read repo evidence and draft an architecture moonshot and clean-sheet retros for a feature and an initiative. |
| [sharpen](skills/prompting/sharpen/SKILL.md) | Rewrite a rough prompt into a sharper one and recommend how to run it (model, effort, workflow). |
| [team-prompt](skills/prompting/team-prompt/SKILL.md) | Compile work into a lead prompt that spawns and steers a Claude Code agent team — team-or-not gate, owned work pieces, self-contained spawn briefs. |
| [subagent-prompt](skills/prompting/subagent-prompt/SKILL.md) | Compile work into a dispatch prompt that fans it out to subagents — subagents-or-not gate, independent pieces, briefs with a return contract. |
| [writing-great-recurring](skills/prompting/writing-great-recurring/SKILL.md) | Stand up a recurring routine end to end — pick the surface, write the recurring prompt, wire it, verify the first firing. |

### performance/

Packaged from Anthropic's "How We Made claude.ai 3x Faster in Two Weeks" (captured in
[`docs/references/anthropic-claude-ai-faster.md`](docs/references/anthropic-claude-ai-faster.md); the
flow audit that produced these is [`docs/assessments/2026-09-24-hill-climbing-flow-audit.md`](docs/assessments/2026-09-24-hill-climbing-flow-audit.md)).

| Skill                              | Description                                                                                      |
|------------------------------------|--------------------------------------------------------------------------------------------------|
| [hill-climbing](skills/performance/hill-climbing/SKILL.md) | The loop that makes one user journey faster: identify, measure (deterministic lab + field signal), decide, ship behind a typed flag, judge, continue or close. |
| [perf-baseline](skills/performance/perf-baseline/SKILL.md) | Write down how fast a repo's journeys are today, build the deterministic lab that fills the rows, check the counts in. |
| [perf-ratchet](skills/performance/perf-ratchet/SKILL.md) | Lock in a measured win: a checked-in ceiling per journey, a rise is red, a fall lowers the ceiling in the same PR. |

### planning/

| Skill | Description |
|---|---|
| [vital-few](skills/planning/vital-few/SKILL.md) | Cut a plan to its vital few, the stories that carry most of its outcome, and park the rest behind a close-out line. |
| [naming-the-property](skills/planning/naming-the-property/SKILL.md) | Name the property a piece of work must hold (from the engineering vocabulary) and turn it into a check placed where the work is judged. |

### verification/

From [cursor/plugins pstack](https://github.com/cursor/plugins/tree/main/pstack) (MIT, licence kept in `skills/verification/LICENSE-pstack`), rewritten for Claude Code.

| Skill | Use it when |
|---|---|
| [verification-principles](skills/verification/verification-principles/SKILL.md) | Model-invoked index over eleven principles: prove it works, explain the number (with a benchmark checklist), sequence verifiable units, test behavior not implementation, fix root causes, attack the premise, make operations idempotent, separate before serializing shared state, build the lever, encode lessons in structure, guard the context window. |
| [create-verification-skill](skills/verification/create-verification-skill/SKILL.md) | A repo has no scripted way to drive the real app; generates `.claude/skills/verify-<app>/` with a feature map. |
| [maintain-verification-skill](skills/verification/maintain-verification-skill/SKILL.md) | The feature map has drifted; source wave plus one live pass, at most one PR of proven corrections. |
| [show-me-your-work](skills/verification/show-me-your-work/SKILL.md) | Long or unattended work needs a reviewable decision trail (one TSV row per decision, `scripts/log.sh`). |
| [blast-radius](skills/verification/blast-radius/SKILL.md) | A small diff you do not trust; find the one fact it is safe because of and prove it by running code. |
| [auditing-tests](skills/verification/auditing-tests/SKILL.md) | A test is red, written, or under review; asks whether a plausible wrong implementation would still pass it, proved by a targeted mutation. |

### lateral-thinking/

| Skill                              | Description                                                                                      |
|------------------------------------|--------------------------------------------------------------------------------------------------|
| [lateral](skills/lateral-thinking/lateral/SKILL.md) | Toolkit router — diagnoses why you're stuck and picks the right technique below. |
| [analogy](skills/lateral-thinking/analogy/SKILL.md) | Forced Analogy — map the problem onto a structurally similar system from a distant domain and transfer its mechanisms back. |
| [concept-fan](skills/lateral-thinking/concept-fan/SKILL.md) | Concept Fan — climb to the concept the current solution serves, then fan out alternative concepts and implementations. |
| [inversion](skills/lateral-thinking/inversion/SKILL.md) | Assumption Inversion — flip each unquestioned assumption behind the current approach and see where the flip could be true. |
| [provocation](skills/lateral-thinking/provocation/SKILL.md) | Provocation (Po) — state something deliberately absurd about the problem and extract useful movement from it. |
| [random-stimulus](skills/lateral-thinking/random-stimulus/SKILL.md) | Random Stimulus — force-fit an unrelated object or phenomenon onto the problem to break familiar associations. |
| [scamper](skills/lateral-thinking/scamper/SKILL.md) | SCAMPER — run one existing idea through seven systematic transformations for disciplined variations. |
| [six-hats](skills/lateral-thinking/six-hats/SKILL.md) | Six Thinking Hats — examine one decision through sequential, non-blended perspectives (facts, feelings, risks, benefits, alternatives, synthesis). |
| [worst-idea](skills/lateral-thinking/worst-idea/SKILL.md) | Worst Possible Idea — design deliberately terrible solutions, then invert what makes them bad into strong features. |

### projects/

| Skill                              | Description                                                                                      |
|------------------------------------|--------------------------------------------------------------------------------------------------|
| [gc-board-and-memory-prune](skills/projects/gc-board-and-memory-prune/SKILL.md) | Prune a Gas City city's work beads and the mayor's memory of sediment, then mail the owner a review digest. |
| [gc-city-audit](skills/projects/gc-city-audit/SKILL.md) | Audit a Gas City (`gc`) city and repair its drift across autonomy, context, efficiency, and config sediment. |
| [gc-city-cleanup](skills/projects/gc-city-cleanup/SKILL.md) | Clean up a stopped or calm Gas City across every host — leftover processes, runtime-dir growth, the jsonl-archive push loop, rig worktrees on Ryzen/Dell/GTX, a dirty shared checkout, and gc doctor flags — measured by a before/after register. Use after `gc stop`, when the user asks to clean up the city, when disk or `.gc/runtime` has grown, or when `gc doctor` shows failures that a restart did not clear. |
| [gc-dolt-disk-reclaim](skills/projects/gc-dolt-disk-reclaim/SKILL.md) | Reclaim disk from a Gas City Dolt database whose orphaned oldgen chunks scheduled compaction skips, by running gc dolt compact --gc-only against the live server. |
| [gc-duplicate-dispatch](skills/projects/gc-duplicate-dispatch/SKILL.md) | Find and settle work beads carrying more than one molecule root or input convoy, so two lanes never run one job. Use before slinging a bead that may already be in flight, when provider quota burns faster than the lane count explains, when two lanes commit to one branch, or when a sling reports success and nothing ever attaches. |
| [gc-host-health](skills/projects/gc-host-health/SKILL.md) | Diagnose CPU and swap health on a Gas City host — runaway child processes, stale swap, swappiness tuning, and agent memory footprint. |
| [gc-mail-backlog](skills/projects/gc-mail-backlog/SKILL.md) | Clear a Gas City unread-mail backlog by harvesting its signal before archiving the residue. |
| [gc-reclaim-register](skills/projects/gc-reclaim-register/SKILL.md) | Record a Gas City reclaim as a six-row before/after register — open beads, hot-list payload, molecule step beads, molecule roots, unread mail, host health — and keep a size drop from being reported as health. |
| [gc-session-churn](skills/projects/gc-session-churn/SKILL.md) | Identify and recover from short-lived codex sessions that discard uncommitted work. The reconciler aggressively retires pool slots, causing session churn where 46% of sessions die under 5 minutes. Stranded sessions trigger bead.dead_assignee_reopened, abandoning work in progress. Watch for session.stranded and session.drain_acked_with_assigned_work. |
| [gc-store-reclaim](skills/projects/gc-store-reclaim/SKILL.md) | Diagnose a slow or erroring Gas City bead store and reclaim it by clearing husk molecules. |
| [gc-troubleshoot](skills/projects/gc-troubleshoot/SKILL.md) | Walk upstream's Gas City troubleshooting pages and translate each check for a city whose Dolt stores bd owns. |
| [owner-catchup](skills/projects/owner-catchup/SKILL.md) | User-invoked. Owner catch-up brief: Gas City mail first, what landed on epics, CI/CD, merging and Gas City since a cutoff, owner action items with exec summaries, and his Linear queue as the first pass left it (settled, ready for a yes, needs you), with his rulings applied. |
| [owner-lookahead](skills/projects/owner-lookahead/SKILL.md) | User-invoked. Owner look-ahead brief: high-priority work in flight now, queued next and planned later, the decisions ahead with exec summaries, and his Linear queue placed on those horizons. |
| [verify-agent-context](skills/projects/verify-agent-context/SKILL.md) | Verify a Gas City's agent context — mayor and seat prompts, seat memory copies, the mayor's memory — against the live city; the target `/maintain-verification-skill` keeps honest. |

## Matt Pocock skills

These used to be vendored copies of skills from [mattpocock/skills](https://github.com/mattpocock/skills),
committed under `skills/` alongside the personal skills above. As of 2026-08-06 they're
installed from the **official Claude Code plugin marketplace** instead — the plugin
tracks upstream releases directly, so there's no vendored snapshot to fall behind.

**Install (once per machine):**

```bash
claude plugin marketplace add mattpocock/skills
claude plugin install mattpocock-skills@mattpocock --scope user
```

`--scope user` matches how these used to be available globally via symlinks — every
project on the machine gets them, not just this repo. Run `claude plugin update
mattpocock-skills` to pick up new releases; a running session needs a restart to see
the update.

| Skill                       | Description                                                                                    |
|------------------------------|-------------------------------------------------------------------------------------------------|
| `mattpocock-skills:grill-with-docs` | A relentless interview to sharpen a plan or design, creating ADRs and a glossary as it goes. |
| `mattpocock-skills:grilling` | Grill the user relentlessly about a plan or design to stress-test it before building.          |
| `mattpocock-skills:domain-modeling` | Build and sharpen a project's domain model: terms in `GLOSSARY.md`, decisions in ADRs. |
| `mattpocock-skills:to-spec` | Turn the current conversation into a spec and publish it to the project issue tracker.          |
| `mattpocock-skills:to-tickets` | Break a plan, spec, or conversation into tracer-bullet tickets with blocking edges.           |
| `mattpocock-skills:triage`  | Move issues and external PRs through a state machine of triage roles into agent-ready briefs.   |
| `mattpocock-skills:implement` | Implement a piece of work based on a spec or set of tickets.                                   |
| `mattpocock-skills:implement-spec` | Implement a whole spec in one run: parallel implementers onto one integration branch.     |
| `mattpocock-skills:tdd`     | Test-driven development — red-green-refactor for features and bugfixes.                         |
| `mattpocock-skills:code-review` | Review changes since a fixed point along two axes: repo Standards and originating Spec.    |
| `mattpocock-skills:pr` | The shape of a PR body: summary visual, before/after evidence, merge-danger call.               |
| `mattpocock-skills:retro` | Look back at a session and suggest changes to the agent's environment, not the code.        |
| `mattpocock-skills:wayfinder` | Plan a large chunk of work as a shared map of investigation tickets, resolved one at a time.   |
| `mattpocock-skills:setup-matt-pocock-skills` | Configure a repo for the engineering skills — issue tracker, triage labels, domain doc layout. |

The plugin also ships several skills this repo never vendored (`diagnosing-bugs`,
`improve-codebase-architecture`, `prototype`, `research`, `codebase-design`, `wizard`,
and the productivity bucket) — see the [upstream README](https://github.com/mattpocock/skills)
for the current full list.

**1.3.0 renamed the domain glossary.** `CONTEXT.md` / `CONTEXT-MAP.md` are now
`GLOSSARY.md` / `GLOSSARY-MAP.md`, and every plugin skill looks only for the new names.
`git mv` an existing file (or re-run `/mattpocock-skills:setup-matt-pocock-skills`, which
offers to) and update the repo's `docs/agents/domain.md`. `resolving-merge-conflicts`
was removed in the same release; `implement-spec`, `pr` and `retro` were added.

**What changed by moving off vendored copies:**

- **Invocation names gained a plugin prefix.** Plugin-provided skills resolve as
  `mattpocock-skills:<skill-name>`, not the bare name (`triage`, `wayfinder`, …) the
  vendored copies used. Any doc, skill, or slash-command reference to one of these
  by bare name needs the prefix — [`docs/agents/issue-tracker.md`](docs/agents/issue-tracker.md)
  and [`docs/agents/domain.md`](docs/agents/domain.md) in this repo have already been
  updated; check any other repo's `CLAUDE.md`/`AGENTS.md` that references them.
- **The skills no longer travel with a `git clone` of this repo.** They lived as
  committed files before; now they're a separate machine-level install. A teammate,
  CI box, or fresh machine that clones this repo does not get them until it also runs
  the `claude plugin install` command above.
- **Codex is unaffected but also unhelped.** Codex doesn't consume Claude Code
  plugins, so `~/.agents/skills/` keeps whatever copies of these skills were already
  there independently of this repo. This repo's `install.sh` was never the source for
  Codex's copies of these particular skills, so nothing broke there — but nothing here
  keeps Codex's copies in sync with upstream either.
