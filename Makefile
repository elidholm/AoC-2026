.PHONY: fmt fmt-check lint check test doctest ci

DAY_DIRS := $(sort $(dir $(wildcard solutions/day-*/*.py test/day-*/*.py)))
TEST_DIRS := test/_infra/ $(sort $(dir $(wildcard test/day-*/*.py)))
PYTHON_FILES := $(wildcard *.py solutions/day-*/*.py)

fmt:
	uv run ruff check --fix .
	uv run ruff format .

fmt-check:
	uv run ruff format --check .

lint:
	uv run ruff check .

# Day folders are checked one at a time: each holds modules named pt1/pt2/test_pt1/test_pt2.
check: doctest
	uv run mypy aoc_common.py aoc.py verify.py new-day.py test/_infra
	@for dir in $(DAY_DIRS); do echo "uv run mypy $$dir"; uv run mypy "$$dir" || exit 1; done

# Day folders are not importable packages, so each is discovered as its own top-level directory.
test: doctest
	@for dir in $(TEST_DIRS); do echo "uv run python -m unittest discover -s $$dir -t $$dir"; uv run python -m unittest discover -s "$$dir" -t "$$dir" || exit 1; done

doctest:
	@for file in $(PYTHON_FILES); do echo "uv run python -m doctest $$file -v"; uv run python -m doctest "$$file" -v || exit 1; done

ci: fmt-check lint check test
