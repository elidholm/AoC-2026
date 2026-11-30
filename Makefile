.PHONY: fmt lint check

DAY_DIRS := $(sort $(dir $(wildcard solutions/day-*/*.py test/day-*/*.py)))

fmt:
	uv run ruff check --fix .
	uv run ruff format .

lint:
	uv run ruff check .

# Day folders are checked one at a time: each holds modules named pt1/pt2/test_pt1/test_pt2.
check:
	uv run mypy aoc_common.py aoc.py verify.py new-day.py test/_infra
	@for dir in $(DAY_DIRS); do echo "uv run mypy $$dir"; uv run mypy "$$dir" || exit 1; done
