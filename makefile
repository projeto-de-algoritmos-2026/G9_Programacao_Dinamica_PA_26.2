PYTHON ?= python3
VENV := .venv
VENV_PYTHON := $(VENV)/bin/python
APP ?= app.py

.PHONY: all venv install run test

all: run

venv:
	@test -x $(VENV_PYTHON) || $(PYTHON) -m venv $(VENV)

install: venv
	$(VENV_PYTHON) -m pip install -r requirements.txt

run: install
	$(VENV_PYTHON) -m streamlit run $(APP)

test: venv
	$(VENV_PYTHON) -m unittest discover -s tests -p 'test_algorithms.py'
