POS-ADM-001 | System administration and governance
==================================================

POS-00 maintains source and deployment control. Functional owners in
:doc:`workflows` maintain their procedures. Engineering implements reviewed
changes. Before each commit inspect staged names and full diff and run the
privacy check. Before pushing inspect all outgoing commits including messages,
paths, patches and refs. Review rendered output and PR text separately.
Use a dedicated branch, tests and reviewed PR. Follow :doc:`release`.

Shared write procedure
----------------------

#. Read native state, schema, approved commit, object version, stable key,
   prior values and target scope. Check minimum rights and dependencies.
#. Present a field diff, impacts, retry key and repair plan. Require explicit
   owner approval covering exactly this operation, except narrow, previously
   authorized recording of supplied intake items under :doc:`routing` (including
   tentative facts marked as such). Capture authorization is not plan approval,
   authority to send correspondence, external calendar mutation or a grant to
   make consequential changes. Recheck version and scope immediately before
   committing. Stop on conflict.
#. Commit once per target and key. Read back native identity, fields,
   relations and resulting dashboard filters. On uncertain outcome query
   by key before retrying. Retry only a confirmed absence idempotently.
#. Reconcile expected and observed results privately per target. Freeze
   dependent writes on partial failure. Report successes, unknowns and failures
   with paste-ready repair steps. Require authorized repair or rollback from
   verified prior state and repeat readback.

Maintenance and incidents
-------------------------

Inventory minimum grants and expiry before use and at each review. Remove
obsolete access through the owner. On disconnect pause writes, reconnect via
approved provider flow, retest scoped reads and reconcile pending keys.
Agree retention and deletion schedules privately before collection. Minimize
stored evidence, restrict encrypted backups and test isolated restores against
counts, relations and samples before relying on recovery. Apply approved expiry
to replicas too. On suspected exposure stop jobs, isolate affected bindings,
have the owner revoke and rotate access, preserve restricted incident evidence,
assess scope and notify the owner. Resume only after repair, retest and approval.
Use offline private drafts during outages.
