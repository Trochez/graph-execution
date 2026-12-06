# Forge native execution protocol

The active Forge root is the sole master. Do not launch a second CLI, external agent framework or simulated agents. Inspect trusted host identity and live tool schemas before dispatch. Actual schemas take precedence.

## Routing and capacity

Upstream `spawn_agents` accepts `agents: [{task, agent?, tags?}]` and a batch-level optional `detached`; it does not advertise a generic model field. A named agent is a configured type, not a unique child ID. Use a verified loaded named agent definition with exact `model: provider::model` hard pin (or an equivalent exposed by the live build) for the approved leaf model. A tag, tier, prompt or Mesh routing does not enforce an exact model. If authorized, create a project-local profile and verify loading before dispatch; otherwise report the missing profile. Preserve the host-specific monthly approval and existing permissions. Record the requested and observed model; reject mismatches.

Inspect effective `mesh.subagents.enabled`, `max_agents`, `max_concurrency`, `max_per_provider`, `max_depth`, budgets, permission mode and tools. Unknown limits are not unlimited. Never disable safety controls or assume that zero removes a cap. Schedule within all effective limits.

## Lifecycle

| Need | Native surface | Rule |
|---|---|---|
| Parallel fan-out | `spawn_agents` | Independent ready deliverables; synchronous by default. |
| Detached admission | `spawn_agents` with `detached: true` | Only if list/wait/cancel are supported; record returned IDs immediately. |
| Status | `list_subagents` | Inspect known identities/model/state. |
| Join | Synchronous result or `wait_for_subagents` | Wait for actual results, not admission. |
| Follow-up | `send_to_agent` | Address uniquely resolved child ID; retains prior context and returns result. |
| Redirect/stop | `steer_subagent` / `cancel_subagent` | Only when available and applicable; confirm stopped before reassigning. |
| Independent peer sessions | `list_sessions` / `message_session` | Different topology, not own children. |

Example (replace profiles/tasks with verified actual values):
```json
{"agents":[{"agent":"approved-leaf-profile","task":"T01: own src/api.py; implement interface; run checks; report evidence."},{"agent":"approved-leaf-profile","task":"T02: own src/parser.py; implement parser; run checks; report evidence."}],"detached":false}
```
Omit detached when unsupported. A synchronous batch can run children concurrently even though the master waits. Follow the live delegation guidance: fan out independently useful deliverables, not routine search or tightly coupled work. Use a bounded follow-up to an existing compatible child for remaining work when possible; do not manufacture extra tasks. If a mandatory leaf cannot be dispatched, report why.

## Scheduling, communication, integration

Dispatch dependency-ready tasks only, with source IDs, verified prerequisites, exact allowed write resources, checks and stop conditions. Prefer flat master dispatch with logical leads; recursive spawning only if supported and within a shared budget. Relay sibling handoffs via returned reports and `send_to_agent`; own children do not appear in `list_sessions`. Direct `message_session` applies only to independently addressable, authorized same-run peer sessions when supported. Record sender/recipient, task, artifact version and acknowledgment. Queued messages are not proof of delivery or stopped writers.

Reserve files and shared non-file resources before dispatch. Verify worktree isolation if relying on it; Forge can fall back to a shared checkout when worktree creation fails. Never parallelize conflicting writes. Inspect changes, merges and integrated checks. Child completion alone does not establish acceptance. Reuse compatible children for bounded next tasks; never duplicate dispatch due to delayed results. Reconcile partial work and confirm old writers stopped before retry or reassignment. On stop, cancel only this run's known active children and confirm quiescence; if synchronous or missing controls prevent cancellation, report the outstanding writer rather than claiming it stopped.

Record host/mode, source/effective plan and artifact fingerprints, observed limits, approvals, logical/native identities, model, task states, messages, checks, and terminal agent status in the master-owned execution record. Preserve common verification/recovery gates. Native transcripts are not proof of Temporal durability or exactly-once execution; mandatory unsupported guarantees remain blockers.

Upstream sources: [tool schemas](https://github.com/Adulari/forge/blob/main/crates/forge-core/src/subagent/requests.rs), [named agent profiles](https://github.com/Adulari/forge/blob/main/crates/forge-config/src/agents.rs), [session messaging](https://github.com/Adulari/forge/blob/main/docs/features/session-messaging.md), [orchestration RFC](https://github.com/Adulari/forge/blob/main/docs/rfcs/subagent-orchestration.md).
