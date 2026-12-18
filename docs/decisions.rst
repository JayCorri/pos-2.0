POS-DEC-001 | Decision registry
===============================

The following functional policy is accepted for inclusion in Source Code:
:doc:`routing` centralizes intake and correspondence disposition while
preserving existing functional authority, capture scope and checkpoint
independence. Watchdog is independently responsible for monitoring the current
schedule, reminders and motivation; it does not route new inputs to managing
workflows. These are system design decisions, not deployment approval.

All numbered entries below are open, owned by the instance owner, with no supersession.
Record approval evidence and replacement ID on resolution. Keep instance
answers private. Each row names rationale, prerequisite and verification.

.. list-table::
   :header-rows: 1

   * - ID and question
     - Why and dependency
     - Verify
   * - D01 formulas, eligibility, rounding and grades
     - Comparable scores require agreed samples
     - Recompute edge cases with owner
   * - D02 legacy taxonomy
     - Prevent loss from ambiguous purpose
     - Reconcile reviewed mappings and totals
   * - D03 calendar routing and precedence
     - Avoid wrong-account writes after inventory
     - Inspect native destination and recurrence
   * - D04 reminder mutation
     - Limit changes pending D03 and explicit scope
     - Read back authorized fields and retry once safely
   * - D05 cadence, alerts, auditor modes and authority
     - Avoid duplicate jobs pending access review
     - Compare effective scope and coverage
   * - D06 dashboard layout
     - Mobile constraints depend on plan and D01
     - Walk through favorites and filters
   * - D07 deployment and rollback mechanics
     - Recovery depends on verified backups and capabilities
     - Rehearse restore and reconcile in isolation
