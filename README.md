# Глоссарий ВКР на FastAPI

## Развертывание

1. Клонируйте репозиторий
```bash
git clone https://github.com/KEKACHY/GlossaryKEKACHY.git
cd GLOSSARYKEKACHY
```
2. Сборка и запуск через Docker
```bash
docker build -t glossary .
docker run -p 8000:8000 glossary
```
3. Перейти в браузер:
```bash
http://127.0.0.1:8000/docs
```
## Операции

- GET `/terms/` — получить список всех терминов  
- GET `/terms/{keyword}` — получить конкретный термин  
- POST `/terms/` — добавить новый термин  
- PUT `/terms/{keyword}` — обновить термин  
- DELETE `/terms/{keyword}` — удалить термин