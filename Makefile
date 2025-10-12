DOCKER_COMPOSE = docker/docker-compose.yaml

.PHONY: build
build:
	docker compose -f $(DOCKER_COMPOSE) build --no-cache

.PHONY: up
up:
	docker compose -f $(DOCKER_COMPOSE) up -d --build

.PHONY: down
down:
	docker compose -f $(DOCKER_COMPOSE) down

.PHONY: logs
logs:
	docker compose -f $(DOCKER_COMPOSE) logs -f --tail=100

.PHONY: status
status:
	docker compose -f $(DOCKER_COMPOSE) ps