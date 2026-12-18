Source Code Auditor
===================

Proposed commands pending owner review, independent of operational Watchdog.

* ``\pos source`` compares approved commit, latest available and applied
  revision per component. Summarize changes without adopting HEAD.
* ``\pos audit`` reads the private deployment register, inspects each prompt,
  workflow, automation, Notion page, schema, view, integration and relevant
  test. Compare normalized expected and observed fingerprints where possible.
  Record time, revisions, evidence, outstanding changes and manual handoffs.
* ``\pos sync`` prepares impact, migration, rollback and verification steps
  only. Never force updates or assume access to another chat.

Report not applicable for excluded scope, blocked for denied actions,
unreachable/unknown for insufficient observation, outdated for applied
revision mismatch and configuration drift for observed discrepancies.
Record multiple findings when needed. Verified current requires direct
matching evidence and passing relevant checks against approved source.
Self-report is insufficient. A newer available revision alone does not
invalidate a verified approved installation. Optional periodic summaries
await approval. Apply separately via :doc:`release` and verify by readback.

Use schemas/deployment.json for each private inspection, including automation
observations. Use null for inaccessible settings. Order grants consistently
before comparison. The offline validator rejects unsupported current claims.
It cannot authenticate an observation or verify that tests actually ran.
