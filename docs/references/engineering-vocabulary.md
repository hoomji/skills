# Engineering vocabulary: 12 terms worth trying

From [Lauren Tan’s Dec. 2, 2026 post](https://x.com/poteto/status/2128224903812006072) and her [Reframe follow-up](https://x.com/poteto/status/2128227297828421937). The definitions and examples below are original explanations, not quotations from the thread.

**Use this as a reference, not as always-loaded instructions.** When a term helps you name what you want, turn it into a specific behavior or check. The examples are starter prompts, not universal requirements or production defaults.

## Game feel

| Term | In plain English | Try asking for |
| --- | --- | --- |
| Coyote time | A brief grace period after leaving a ledge when jumping still works. | Accept a jump for 80 ms after walking off a platform; reject it after that window. |
| Hitstop | A very brief freeze on impact that makes a hit feel weightier. | Freeze the attacker and target for a few frames on a heavy hit without pausing the rest of the scene. |
| Impact frame | A distinct visual frame or moment that emphasizes the instant of contact. It needn't pause the action. | Add a sharp silhouette or flash at contact so the hit reads clearly even with hitstop turned off. |

## User experience and resilience

| Term | In plain English | Try asking for |
| --- | --- | --- |
| Perceived latency | How long a wait feels to a person, which can differ from how long the operation takes. | Show useful progress immediately and measure time to first useful feedback separately from total completion time. |
| Optimistic UI | Showing an expected result before the server confirms it, then reconciling success or failure. | Show the new label immediately; if saving fails, restore the old label and explain why. |
| Graceful degradation | Preserving useful behavior when a component or capability is unavailable. | If previews fail, keep the text and links usable and mark previews unavailable. |
| Progressive disclosure | Showing the essentials first and revealing detail when the user asks for it. | Show the failing CI step first; put environment metadata and full logs behind an expandable section. |
| Information scent | Clues that tell someone whether following a link or label will get them what they need. | Replace “Details” with “View failed test output” and check whether people choose it when looking for the failure. |

## Concurrency and correctness

| Term | In plain English | Try asking for |
| --- | --- | --- |
| Liveness | A property that says some desired progress eventually happens, under stated assumptions. | Assuming a healthy worker and fair scheduling, check that every accepted job eventually completes or reaches an explicit failed state. |
| Deadlock freedom | The system cannot get stuck because participants are waiting on each other in a cycle. It doesn't guarantee that every participant gets a turn. | Exercise opposite lock-acquisition orders and check that no circular wait is reachable. |
| Linearizability | Each concurrent operation appears to take effect at one instant between its start and finish, respecting the real-time order of non-overlapping operations. | For a shared counter, check whether recorded increments and reads admit such an order, rather than just checking the final count. |
| Vacuously true | A conditional or universal check passes because no case ever triggers it, not because the behavior was exercised. | When checking that failed jobs have an error, seed at least one failed job and assert that the assertion actually saw it. |

Further reading: [React on optimistic updates](https://react.dev/reference/react/useOptimistic) and [Herlihy and Wing on linearizability](https://www.cs.columbia.edu/~wing/publications/HerlihyWing89a.pdf).

## Adding more terms

Add a term after it helps you make a decision or write a better check. Keep the entry to the term, one plain definition, one concrete ask, and a source when useful. Keep repo-specific definitions in that repo’s glossary and personal learning notes in your vault. Agents reach this page through the [naming-the-property](../../skills/planning/naming-the-property/SKILL.md) skill, which picks at most three terms that change a decision and turns each into a check; that skill's table is where a new term's signal and check shape go. Root agent instructions point to the skill by need, never to this page.
