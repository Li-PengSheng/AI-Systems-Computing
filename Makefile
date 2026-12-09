.PHONY: help env build build-release build-debug build-asan test test-cpp test-asan test-py benchmark clean

PYTHON ?= $(shell if [ -x .venv/bin/python ]; then echo .venv/bin/python; else echo python3; fi)
PYTEST := $(shell if [ -x .venv/bin/pytest ]; then echo .venv/bin/pytest; elif command -v pytest >/dev/null 2>&1; then echo pytest; fi)

help:
	@echo "Stage 1 - Tensor & Memory Performance Lab (CPU)"
	@echo "Targets:"
	@echo "  make env          Generate docs/environment.md baseline report"
	@echo "  make build        Configure and build C++ Release target"
	@echo "  make build-debug  Configure and build C++ Debug target"
	@echo "  make build-asan   Configure and build C++ ASan+UBSan target"
	@echo "  make test         Run C++ (Release + ASan) and Python tests"
	@echo "  make benchmark    Run Module 0 toolchain smoke benchmark"
	@echo "  make clean        Remove build/ directory"

env:
	$(PYTHON) scripts/collect_env.py

build: build-release

build-release:
	cmake --preset release
	cmake --build --preset release

build-debug:
	cmake --preset debug
	cmake --build --preset debug

build-asan:
	cmake --preset asan
	cmake --build --preset asan

test-cpp: build-release
	ctest --preset release

test-asan: build-asan
	ctest --preset asan

test-py:
	@if [ -x .venv/bin/pytest ]; then \
		.venv/bin/pytest; \
	elif command -v pytest >/dev/null 2>&1; then \
		pytest; \
	else \
		echo "[info] pytest not found; falling back to python3 -m unittest"; \
		$(PYTHON) -m unittest discover -s tests -v; \
	fi

test: test-cpp test-asan test-py

benchmark: build-release
	$(PYTHON) scripts/run_smoke_bench.py

clean:
	rm -rf build
