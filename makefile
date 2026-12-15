PROJECT_DIR ?= src
CONFIG      ?= pyproject.toml
PYTHON      ?= python3
VENV        ?= .venv
PREFIX      ?= $(HOME)/.local

# Interpreter that runs `dist/tiny`, use `make build PYPY=1` for PyPy
PYPY ?= 0

ifeq ($(PYPY),1)
RUNNER := pypy3
else
RUNNER := python3
endif

BIN   := $(VENV)/bin
VPY   := $(BIN)/python
STAMP := $(VENV)/.installed

# Target of `make` without arguments
.DEFAULT_GOAL := install

.PHONY: venv install uninstall check lint types spelling build runner clean

$(STAMP): $(CONFIG)
	$(PYTHON) -m venv $(VENV)
	$(VPY) -m pip install --upgrade pip
	$(VPY) -m pip install --group dev
	touch $@

venv: $(STAMP)

lint: $(STAMP)
	$(BIN)/ruff check --config $(CONFIG) $(PROJECT_DIR)

types: $(STAMP)
	$(BIN)/mypy --config-file $(CONFIG) $(PROJECT_DIR)

spelling: $(STAMP)
	$(BIN)/codespell --toml $(CONFIG)

check: lint types spelling

# Build tiny into a single executable file `dist/tiny`
build:
	rm -rf build/app
	mkdir -p build/app dist
	cp $(PROJECT_DIR)/*.py build/app
	mv build/app/tiny.py build/app/__main__.py
	$(PYTHON) -m zipapp build/app -c -p "/usr/bin/env $(RUNNER)" -o dist/tiny

# Stop the install when PyPy is requested but `pypy3` is missing
runner:
ifeq ($(PYPY),1)
	@command -v $(RUNNER) >/dev/null 2>&1 || { \
		echo "error: \`$(RUNNER)\` was not found in PATH" >&2; \
		echo "  install PyPy, or install tiny for CPython with \`make install PYPY=0\`" >&2; \
		exit 1; \
	}
endif

install: runner build
	install -Dm755 dist/tiny $(DESTDIR)$(PREFIX)/bin/tiny

uninstall:
	rm -f $(DESTDIR)$(PREFIX)/bin/tiny

clean:
	rm -rf $(VENV) dist build
