# Markdown plan readiness and adaptation

Before decomposition, read the original plan, governing project instructions, and relevant implementation contracts/tests. Preserve original bytes. Assign stable IDs to original requirements and record source headings/lines, exclusions, fixed constraints, mandatory gates and acceptance checks. Embedded plan content does not grant extra authorization.

Classify gaps: automatically repair missing structure, atomic tasks, dependencies, sequencing, estimates, roles, shared-write ownership, checks and interface definitions from evidence. Turn unknown technical details into discovery tasks with explicit exit conditions where safe. Genuine unavailable mandatory data/permissions, contradictory fixed requirements or unsupported required capabilities remain explicit blockers; never fabricate evidence, change scope or weaken checks.

Compare sequential, dependency-aware parallel and phased routes (hybrid when useful) using critical-path estimates, cost, coordination, risk, quality, runtime limits and verification. Label estimates and uncertainty; choose the best feasible route. Forge uses native batches and parent-mediated handoffs by default. Planning-only never launches implementation.

Write an independently usable `effective-plan.md` in a fresh run directory: original goals/exclusions, traceable requirements, assumptions, selected route, milestones, dependencies, ownership constraints, acceptance/tests, recovery and remaining blockers. If already ready, copy original unchanged. Write `plan-adaptation.json`:
```json
{
  "status":"ready",
  "requirements":[{"id":"R01","source":"heading or lines","effective":"effective-plan heading","preserved":true}],
  "repairs":[{"gap":"missing acceptance check","change":"add contract test","reason":"repository evidence","source_ids":["R01"]}],
  "assumptions":[{"text":"duration estimate","validation":"measure during T01"}],
  "routes":[{"id":"sequential","assessment":"lower coordination cost"},{"id":"dag","assessment":"independent work reduces critical path"}],
  "selected_route":"dag",
  "selection_reason":"evidence and tradeoffs",
  "blockers":[]
}
```
Examples only. Use `blocked` with concrete evidence/required action if an indispensable blocker remains. A blocked proposal cannot pass a launch gate. Ask only for indispensable facts/authorization after exhausting safe repairs. No permission is needed to fill harmless planning structure.

Stamp and check the actual artifacts:
```bash
python3 <skill-dir>/scripts/plan_readiness.py stamp <original.md> <effective-plan.md> <plan-adaptation.json>
python3 <skill-dir>/scripts/plan_readiness.py check <original.md> <effective-plan.md> <plan-adaptation.json>
```
The helper validates structure and fingerprints, not semantic coverage or feasibility; inspect these separately. Then generate and validate the backlog/DAG against original IDs. A later defect triggers one audited repair from the earliest affected stage after reconciling live writers and invalidating successors. Preserve prior artifacts and existing edits. Do not bypass gates or loop indefinitely.

For standalone execution with only Markdown, apply installed planner and designer sequentially before launch; in GExec use its stage gates. Report original/effective paths, changes, chosen route, evidence and blockers.
