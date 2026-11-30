.PHONY: fmt lint

fmt:
	uv run ruff check --fix .
	uv run ruff format .

lint:
	uv run ruff check .
