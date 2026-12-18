POS 2.0
========

Public, manual-first Personal Operating System foundation under MIT.
Start at docs/index.rst for the requirements map and docs/bootstrap.rst
for source selection. No instance is bundled. Keep private material outside
the checkout, including local builds and review artifacts containing such data.

From the repository root with Python 3.12::

   python -m venv .venv
   .venv/bin/python -m pip install -r requirements.txt
   make check

Open docs/_build/html/index.html locally. See docs/release.rst before
commissioning. The initial brief is historical. Use Git history and release
tags for revisions.
