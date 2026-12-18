POS-REG-002 | Resource directory and Notion adapters
====================================================

Resolve the logical keys below only in a separate private registry. Record
provider, account, native resource and credential-store reference per binding.
Check least privilege and capability per operation. Never store credentials
in configuration. Each adapter reports source, stable native key, version,
freshness, coverage and error per target. Exhaust pages before claiming
complete coverage. Follow :doc:`administration` for every mutation.

* datastore — Notion root, linked entities in :doc:`data` and favorites in
  :doc:`planning`. Read operational scope. Approved edits by logical key only.
* calendars — one binding per native source. Read all per :doc:`calendar`.
  Explicit destination required for writes.
* projects — read checkpoint status. Separate explicit checkpoint command
  and grant required for writes. Planning never edits checkpoints implicitly.
* register — restricted owner deployment inventory and private evidence per
  :doc:`auditor`. No public mirror.

Notion template recipe
----------------------

For each entity create a database manually using its key as title, dates as
date properties, minutes as numbers, flags as checkboxes, enums as selects
and references as relations after all targets exist. Use text for narrative.
Enforce uniqueness, history and interval checks outside the UI. Instantiate
the following page definitions with linked filters and the layouts in
:doc:`planning`. Check archived records remain accessible. API creation
of records or properties requires verified endpoint support and grants.
Configure unsupported views, relations and templates manually. Flat import
alone cannot establish them.

.. literalinclude:: ../config/pages.json
   :language: json
