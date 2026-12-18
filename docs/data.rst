POS-DATA-001 | Data dictionary and migration
============================================

schemas/records.json defines Notion logical properties, required keys,
types and nullability. Each collection has unique immutable id and unique
(source, source_key) for provenance and retries. The relation annotation
names the target collection by id. External project and event keys resolve
privately via :doc:`resources`. Use offset timestamps, local session dates
and integer minutes (_min). Null means unknown, never zero.

Objectives
   Strategy and criteria from approved horizons. Parent links roll up.
   Freeze original Finisher membership for each period.
Sessions
   Dated plans and reviews from the owner. Keep original text immutable.
   Append revisions linked to prior session and keep board transcriptions.
Tasks
   Captured commitments and dependencies. Preserve first accepted estimate.
   Update current forecast and remaining effort separately across sessions.
   Apply :doc:`routing` for source classification, functional ownership and
   disposition. Keep proposed estimate distinct from accepted original/current
   values. Until structured metadata is supported, preserve disposition, owner,
   horizon, confirmation/authorization and handoff in the canonical task's
   private context or notes, not a new table or an execution observation.
Allocations
   Planned intervals from accepted scheduling. Link replacements to prior
   rows with reason. Exclude superseded or alternative blocks from current
   totals unless selected. Never erase baseline.
Executions
   Independent observations keyed to the originating evidence. Record active
   human effort separately from elapsed, waiting and unattended AI time.
   Allow multi-session partial work, unplanned activity and unattempted tasks
   without invented actuals. See :doc:`performance` for quality.

Apply :doc:`administration` retention rules. Before incompatible schema
changes increment schema_version and require reviewed migration. Export
authorized schema and records separately into private storage. Stage additive
copies preserving IDs, raw labels, provenance and portable relations. Log
mapping, confidence, reviewer and ambiguities. Compare counts, identities,
links, nulls, units, overlaps and metrics before and after. Freeze competing
writers. Require approved cutover and rollback plan, verify new reads and
restore original routing on authorized reversal.
