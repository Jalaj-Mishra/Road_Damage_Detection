# Makefile
.PHONY: run migrate lint test

run:
	python manage.py runserver

migrate:
	python manage.py makemigrations && python manage.py migrate

lint:
	black . && isort . && flake8 .

test:
	pytest tests/ -v --cov=apps

docker-up:
	docker-compose up --build

logs:
	tail -f logs/app.log
