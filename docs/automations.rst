POS-REG-003 | Automation registry
=================================

Candidate entries only. No prompt or schedule approved here. Each private
entry uses its role's :doc:`workflows` procedure and the Automation starter
in :doc:`bootstrap`. Require owner signoff on exact pointers before enabling.
Weekly preparation feeds POS-02 exclusively and cannot accept plans.
Watchdog monitors the current schedule and delivers permitted execution and
motivational notifications; it is not the intake or workflow routing service.
The optional auditor checks deployment drift. New inputs are the responsibility
of :doc:`routing`, a distinct shared procedure, not an enabled job. Do not
assign routing, commitment capture or managing-chat handoffs to Watchdog.

Keep intended source, role, prompt, schedule and grants separate from observed
task ID, effective settings, last run, coverage and evidence. Compare both
with :doc:`auditor`. Flag legacy prompts, wrong authorities and duplicate
scheduled owners. Suspend reliance pending reconciliation.

.. literalinclude:: ../config/automations.json
   :language: json

Use schemas/automations.json for the disabled public catalog and
schemas/deployment.json for the private intended and observed entry per role.
Link each inspection to restricted run evidence including last run time.
