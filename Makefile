.PHONY: install test smoke e2e headed parallel report clean

install:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && playwright install chromium

test:
	pytest

smoke:
	pytest -m smoke

e2e:
	pytest -m e2e

headed:
	HEADLESS=false pytest --headed

parallel:
	pytest -n auto

report:
	open reports/report.html

clean:
	rm -rf reports test-results .pytest_cache
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
