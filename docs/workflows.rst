POS-REG-001 | Workflow and component directory
==============================================

Each row assigns one functional owner. Read only the named inputs through
:doc:`resources` plus the shared context in :doc:`planning` for planning
roles. Outputs are drafts until :doc:`administration` permits a write.
Keep input coverage, resulting keys and acceptance or readback evidence
privately. On failure use the manual fallback in :doc:`bootstrap`.
Explicit modes use the named planning modes after ``\pos``. Control roles
are separate. Direct Routing Planner submissions are intake by default; that
service has no new explicit trigger or independent planning authority.

.. list-table::
   :header-rows: 1

   * - Role
     - Trigger and inputs
     - Procedure and expected evidence
   * - POS-00 Administration
     - Change or incident, deployment register
     - :doc:`administration` for verified change record
   * - POS-01 daily
     - Morning and evening, dated plan and execution
     - :doc:`planning` for confirmed day and reviewed outcomes
   * - POS-02 weekly
     - Sunday, milestones and project status
     - :doc:`planning` for accepted weekly baseline
   * - POS-03 review
     - Friday, original goals and results
     - :doc:`planning` for scorecard and verified wins
   * - POS-04 monthly
     - Month-end, quarterly objectives
     - :doc:`planning` for updated month boxes
   * - POS-05 quarterly
     - Month ahead and quarter start, strategy
     - :doc:`planning` for three reconciled months
   * - POS-06 annual
     - Year boundary, annual results
     - :doc:`planning` for accepted Battleboard
   * - Routing Planner (cross-functional)
     - Direct submission, external-to-planning inputs, correspondence or capture
     - :doc:`routing` for reconciled identity, disposition, functional handoff
       and verified persistence or reported gap
   * - Capture
     - Any conversation, explicit capture or supplied commitment
     - :doc:`routing` for the same classification and reconciliation policy
   * - POS-07 Contingency
     - Disruption, active plan
     - :doc:`calendar` for linked revision
   * - Performance
     - Horizon review, plans and actuals
     - :doc:`performance` for qualified metrics
   * - Watchdog
     - Configured window, currently accepted schedule and planning checkpoints
     - :doc:`calendar` for schedule reminders, motivation, and coverage or
       recovery guidance; not intake or cross-workflow routing
   * - Source Code Auditor
     - On request, source and register
     - :doc:`auditor` for component findings
