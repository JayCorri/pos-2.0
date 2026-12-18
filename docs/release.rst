POS-REL-001 | Release, manual commissioning and backlog
=======================================================

This candidate has no deployment approval. Before release review changes,
compatibility, :doc:`decisions`, migration and reversal with the owner.
After reviewed merge and explicit release approval tag the exact tested
commit. Record owner-selected deployment commit privately. Never follow a
moving branch automatically.

Manual bootstrap for existing installations
---------------------------------------------

#. Review legacy assets read-only in private. Inventory stale prompts and
   views, missing estimates and actuals, incomplete calendar access and
   duplicate schedules. Resolve gaps or mark affected workflows degraded.
#. Copy this example outside Git. Validate against schemas/instance.json.
   Null commit means uncommissioned. Resolve symbolic bindings per
   :doc:`resources`. Set approved revision and owner-confirmed settings.
   Only settings are tunable. Use local review windows with zone, positive
   counts, fractional reference, calendar keys and minute thresholds.
   Alert settings require separate grants. Never override core controls.
#. Dry-run the Notion recipe, :doc:`data` migration and favorite filters on
   paper. List field changes, unsupported steps, backups and reversal.
   Obtain scope approval and apply :doc:`administration` per target.
   Stop on discrepancy and reconcile before continuing.
#. Install :doc:`bootstrap` starters manually. Verify with :doc:`auditor`
   and :doc:`verification`. Require owner acceptance before activation.
   Keep evidence private. After roughly 30 days review usage, friction,
   planning adherence, capture, estimates, outcomes and recovery.

.. literalinclude:: ../config/instance.json
   :language: json

Implementation backlog
----------------------

First settle D01 and extend executable metric examples. Then resolve D02–D07
before corresponding production work. Provider adapters, private binding and
fingerprint inspection, automated provisioning, migration, public installer,
scheduler and live controls remain deferred. Auxiliary work separately covers
portable Lakehouse analytics and private static or authenticated dashboards
if plan limits require them. No public embedding, provisioning or spending.
