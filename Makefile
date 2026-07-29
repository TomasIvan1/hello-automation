run:
	uv run src/hello_automation/main.py

lint:
	uv run ruff check
	uv run mypy src/hello_automation/main.py

format:
	uv run ruff format
