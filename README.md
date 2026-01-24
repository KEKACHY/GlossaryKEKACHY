# Глоссарий ВКР на FastAPI

## Развертывание

1. Клонируйте репозиторий
```bash
git clone --single-branch -b REST.-FastAPI.-Swagger https://github.com/KEKACHY/GlossaryKEKACHY.git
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
http://localhost:8080/
```
4. Для Swagger
http://localhost:8000/docs
## Операции

- GET `/glossaries/` — получить список всех терминов  
- GET `/glossaries/{keyword}` — получить конкретный термин  
- POST `/glossaries/` — добавить новый термин  
- PUT `/glossaries/{keyword}` — обновить термин  
- DELETE `/glossaries/{keyword}` — удалить термин
