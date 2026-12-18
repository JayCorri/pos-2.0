PYTHON = .venv/bin/python
.PHONY: check
check:
	$(PYTHON) validate.py
	$(PYTHON) -m unittest discover -s tests -v
	$(PYTHON) -m sphinx -E -a -n -W --keep-going -b html docs docs/_build/html
