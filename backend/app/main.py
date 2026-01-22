from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app import models, schemas, crud
from app.database import SessionLocal, engine
from app.initial_data import TERMS

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Глоссарий ВКР")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def load_initial_data():
    db: Session = SessionLocal()
    db.query(models.Term).delete()
    db.commit()

    for term in TERMS:
        db.add(models.Term(**term))
    db.commit()
    db.close()


# ----------------------
# CRUD endpoints
# ----------------------

@app.get("/terms/", response_model=list[schemas.Term])
def get_terms():
    db: Session = SessionLocal()
    terms = crud.get_terms(db)
    db.close()
    return terms


@app.get("/terms/{keyword}", response_model=schemas.Term)
def get_term(keyword: str):
    db: Session = SessionLocal()
    term = crud.get_term(db, keyword)
    db.close()
    if not term:
        raise HTTPException(status_code=404, detail="Term not found")
    return term


@app.post("/terms/", response_model=schemas.Term)
def create_term(term: schemas.TermCreate):
    db: Session = SessionLocal()
    db_term = crud.get_term(db, term.keyword)
    if db_term:
        db.close()
        raise HTTPException(status_code=400, detail="Term already exists")
    new_term = crud.create_term(db, term)
    db.close()
    return new_term


@app.put("/terms/{keyword}", response_model=schemas.Term)
def update_term(keyword: str, term: schemas.TermCreate):
    db: Session = SessionLocal()
    updated = crud.update_term(db, keyword, term)
    db.close()
    if not updated:
        raise HTTPException(status_code=404, detail="Term not found")
    return updated


@app.delete("/terms/{keyword}")
def delete_term(keyword: str):
    db: Session = SessionLocal()
    success = crud.delete_term(db, keyword)
    db.close()
    if not success:
        raise HTTPException(status_code=404, detail="Term not found")
    return {"detail": "Term deleted"}
