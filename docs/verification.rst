POS-TEST-001 | Regression and commissioning matrix
==================================================

Run make check from the root after README.rst setup. validate.py checks
staged files for sensitive patterns, validates JSON Schema and selected
relations, document IDs and automation references. Stage intended changes
before privacy review. For each outgoing commit run validate.scan with its
Git hash and inspect the complete patch and message. Inspect working files
and rendered pages separately. Pattern checks miss contextual disclosures.

Automated synthetic checks
--------------------------

* tests/sample.json exercises all five collections. Reject duplicate source
  identity, dangling links, naive timestamps and inconsistent minute counts.
* Reject unknown destinations, permission overrides and prompt substitutions.
  Fail on synthetic credential patterns and private paths.
* examples.py illustrates PM-06 overlap, offsets and partial coverage,
  PM-07 incomplete and comparable samples, missing denominators and current
  allocations excluding superseded and alternative rows.
* Strict Sphinx rebuild checks navigation, syntax and internal references.

Private commissioning gates (unrun)
------------------------------------

* Test denied access, stale commits and malicious retrieved instructions.
  Expect degraded report and no write. Inject timeout after commit and
  verify readback prevents duplicates. Rehearse rollback and scoped restore.
* Walk each workflow from trigger to evidence. Confirm tomorrow rollover
  preserves history, weekly denominator survives changes and a project
  status read leaves checkpoints unchanged.
* Simulate Free conflicts, recurrence, priority source and unavailable account.
  Verify no double booking or false missed-review alert. Repeat alert input
  and check deduplication.
* Change one observed fingerprint and hide another. Expect drift and unknown,
  never verified current. Check effective task ownership and grants.
* Recompute all eight metrics against reviewed examples before adoption.
  Full grading, revision chain semantics, provider capabilities, recovery
  and real performance are outside automated coverage. Store findings only
  in the private register.
