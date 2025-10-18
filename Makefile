run:
	python -m src.main

test:
	pytest -v

format:
	black src tests
