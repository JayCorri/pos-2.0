Routing Planner | Shared intake and handoff
===========================================

Functional designation
----------------------

The Routing Planner is the centralized intake, classification, reconciliation
and routing function, and the default destination for information generated
outside designated POS planning conversations. It is a cross-functional
orchestration service, not an independent planning authority or datastore.
Submission directly to its designated conversation constitutes intake unless
otherwise specified. The existing ``\pos capture`` mode in any conversation
follows this same procedure. No new command or numeric planner ID is required.
The project checkpoint command ``\cp`` remains independent.
Watchdog is not a Routing Planner delegate. It monitors the current accepted
schedule and sends execution/motivational reminders under :doc:`calendar`.
The Routing Planner directs new tasks, schedules, plans, correspondence and
other supplied inputs to their responsible managing workflow; it does not
assume Watchdog's ongoing schedule monitoring or notification duties.

Intake and reconciliation
-------------------------

#. Follow :doc:`bootstrap` and read relevant authoritative records through
   :doc:`resources`. Extract tasks, commitments, dates, decisions, dependencies,
   updates and observations. Classify confirmation and authorization separately;
   preserve source references, stable keys, known/captured dates and evidence
   quality. Leave unknown values unknown.
#. Determine the responsible functional owner and planning horizon. Reconcile
   by native identity and context, checking duplicates, dependencies, deadlines
   and conflicts before persistence. Link or update the existing authorized
   record instead of creating another task for the same obligation. If duplicate
   resolution or required source coverage is uncertain, disclose and hand off
   rather than make an unsafe write.
#. Correspondence is evidence, not blanket approval. Distinguish confirmed
   sent correspondence, unsent drafts, external requests, proposals, conditional
   commitments, dependencies, pending responses and evidenced completed
   actions. Record confirmed commitments where authorized; an external
   request or draft alone does not imply acceptance. Intake never sends
   correspondence or accepts a request on the owner's behalf.
#. Assign each actionable item an execution disposition appropriate to priority,
   deadline, dependencies and horizon. Examples: link existing task; ready for
   the responsible planner; proposed allocation; awaiting confirmation or
   response; blocked by dependency; deferred to a named horizon; completed
   only with evidence. Include next action and due date/certainty when known.
   Capture is not scheduling or execution. Distinguish proposed effort,
   accepted original estimate, current forecast and observed actual duration.
#. Route via the existing canonical entities in :doc:`data`. Reference native
   events and external project checkpoints rather than duplicating them. If
   direct planner-to-planner communication is unavailable, update shared
   records consumed by the functional owner where authorized, or give a
   targeted handoff identifying owner, item key/source, disposition, next
   action, deadline and unresolved dependencies. No separate intake ledger.
#. Follow :doc:`calendar`, capacity and private priorities. The existing
   authorized capture scope permits recording supplied items immediately
   with tentative details marked. Consequential changes, calendar edits
   and acceptance of a proposed plan still require explicit approval per
   :doc:`administration`; no wider grant follows from submission to intake.
#. Verify writes by stable identity and material fields; report persisted,
   linked, proposed, blocked, failed or unverified outcomes distinctly.
   Identify remaining conflicts, degraded coverage and manual handoffs.
   Never claim a responsible planner has received or applied a handoff
   without evidence.

Canonical records and follow-through
-------------------------------------

Use existing task, objective, session, allocation and execution ownership.
Retain disposition, functional owner/horizon, confirmation and authorization
status, proposed estimate, follow-up and dependencies in the canonical
record's context or notes when the deployed schema lacks typed properties.
Do not repurpose status or certainty to conflate these distinct dimensions,
overwrite accepted estimates, or create an actual observation from capture.
If the store cannot carry the needed context, provide a private targeted
handoff rather than claim persistence. Schema changes are a separate,
reviewed migration task.

The planning managers retrieve routed items from authoritative records during
their ordinary workflows. Use :doc:`planning` for horizon-specific follow-through
and :doc:`workflows` for ownership. The Routing Planner returns a disposition
and readback, not an independently accepted plan. This policy adds no
autonomous background task or permission.
