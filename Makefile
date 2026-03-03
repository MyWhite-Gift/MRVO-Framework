.PHONY: install test run docker-up

install:
	pip install -r requirements.txt

test:
	pytest tests/ -v

run:
	python src/web/app.py

docker-up:
	docker-compose up -d