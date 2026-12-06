# MSR 2027 Skill-Harness Boundary - top-level build entry points
#
# Usage (Windows / PowerShell):
#   make PYTHON=D:/anaconda/python.exe test
#   make PYTHON=D:/anaconda/python.exe check
#
# The PYTHON variable is intentionally not hard-coded to a personal path:
# every member points it at their own interpreter.

PYTHON   ?= python
LATEXMK  ?= latexmk
PAPER    := paper
BUILD    := paper/build
MAIN     := main

.DEFAULT_GOAL := help

.PHONY: help setup test figures paper paper-manual clean check verify status

help:
	@echo "Targets:"
	@echo "  make setup        install python requirements (pandas, matplotlib, pytest, pypdf, pyyaml)"
	@echo "  make test         run unit tests (pytest)"
	@echo "  make figures      regenerate paper/figures/fig1_framework.{pdf,png}"
	@echo "  make paper        compile paper/build/main.pdf with latexmk (IEEEtran)"
	@echo "  make paper-manual compile without latexmk (pdflatex + bibtex x3)"
	@echo "  make clean        remove build products, caches and generated pdf"
	@echo "  make check        compile + verify citations, page budget, anonymity, placeholders"
	@echo "  make verify       alias of check"
	@echo "  make status       git branch + short status"

setup:
	$(PYTHON) -m pip install -r requirements.txt

test:
	$(PYTHON) -m pytest -q

figures:
	$(PYTHON) scripts/make_figures.py

paper: figures
	cd $(PAPER) && BIBINPUTS=".." $(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -outdir=build $(MAIN).tex

paper-manual: figures
	cd $(PAPER) && $(PYTHON) ../scripts/build_paper_manual.py

clean:
	$(PYTHON) scripts/clean_paper.py

check: paper
	$(PYTHON) scripts/check_paper.py
	$(PYTHON) scripts/check_repo.py

verify: check

status:
	-git branch --show-current
	-git status --short
