# Глоссарий ВКР на RPC. gRPC. Protobuf

## Описание

Проект реализует:
Glossary gRPC сервис — хранение и предоставление терминов ВКР.
Graph gRPC сервис — хранение и предоставление связей между терминами (semantic graph).
HTTP-прокси на FastAPI — REST API для работы фронтенда с обоими gRPC сервисами.
Frontend на Vue 3 — визуализация графа и списка терминов через Cytoscape.

Архитектура проекта:
Frontend ↔ HTTP Proxy ↔ (Glossary gRPC + Graph gRPC)
по другому у меня никак не получилось вывести все во vue

## Развертывание

1. Клонируйте репозиторий
```bash
git clone --single-branch -b RPC.-gRPC.-Protobuf https://github.com/KEKACHY/GlossaryKEKACHY.git
cd GLOSSARYKEKACHY
```
2. Сборка и запуск через Docker
```bash
docker compose build
docker compose up
```
При ошибках в папке frontend запустить npm ci.

3. Перейти в браузер:
```bash
http://localhost:8081/
```
