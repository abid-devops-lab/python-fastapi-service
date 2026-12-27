.PHONY: lint test build run deploy clean

lint:
	ruff check . && ruff format --check .

test:
	pytest -v

build:
	python3 -m compileall -q app tests
	mkdir -p dist
	tar --exclude='__pycache__' -czf dist/python-fastapi-service.tar.gz app requirements.txt

run:
	uvicorn app.main:app --host 127.0.0.1 --port 8080

deploy:
	sudo systemctl restart python-fastapi-service
	sudo systemctl status python-fastapi-service --no-pager

clean:
	rm -rf dist .pytest_cache
	find . -type d -name __pycache__ -exec rm -rf {} +
