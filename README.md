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

- GET `/glossaries/` — получить список всех терминов  
- GET `/glossaries/{keyword}` — получить конкретный термин  
- POST `/glossaries/` — добавить новый термин  
- PUT `/glossaries/{keyword}` — обновить термин  
- DELETE `/glossaries/{keyword}` — удалить термин