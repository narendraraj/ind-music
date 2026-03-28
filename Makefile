PYTHONPATH=src

.PHONY: help install deps up migrate test shell

help:
	@echo "Available targets:"
	@echo "  install" 
	@echo "  up"
	@echo "  migrate"
	@echo "  test"
	@echo "  shell"

install:
	pip install -r requirements.txt

up:
	docker compose up --build

migrate:
	docker compose run web python manage.py migrate

test:
	coverage run -m pytest
	coverage report --fail-under=50

shell:
	docker compose run web python manage.py shell
