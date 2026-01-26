# server.py
from concurrent import futures
import grpc
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from services.glossary import glossary_pb2
from services.glossary import glossary_pb2_grpc
from app.initial_data import GLOSSARIES

# --- SQLAlchemy setup ---
SQLALCHEMY_DATABASE_URL = "sqlite:///./glossary.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class GlossaryModel(Base):
    __tablename__ = "glossaries"
    id = Column(Integer, primary_key=True, index=True)
    term = Column(String, unique=True, index=True)
    definition = Column(String)

# --- gRPC Service ---
class GlossaryService(glossary_pb2_grpc.GlossaryServiceServicer):

    def GetGlossary(self, request, context):
        db: Session = SessionLocal()
        glossary = db.query(GlossaryModel).filter(GlossaryModel.id == request.id).first()
        db.close()
        if glossary:
            return glossary_pb2.Glossary(id=glossary.id, term=glossary.term, definition=glossary.definition)
        else:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Glossary not found")
            return glossary_pb2.Glossary()

    def ListGlossaries(self, request, context):
        db: Session = SessionLocal()
        glossaries = db.query(GlossaryModel).all()
        db.close()
        items = [glossary_pb2.Glossary(id=g.id, term=g.term, definition=g.definition) for g in glossaries]
        return glossary_pb2.Glossaries(items=items)

def populate_db():
    db: Session = SessionLocal()
    if db.query(GlossaryModel).first():
        db.close()
        return  
    for entry in GLOSSARIES:
        g = GlossaryModel(term=entry["keyword"], definition=entry["description"])
        db.add(g)
    db.commit()
    db.close()
    print("Database populated")

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    glossary_pb2_grpc.add_GlossaryServiceServicer_to_server(GlossaryService(), server)
    server.add_insecure_port("0.0.0.0:50051")
    server.start()
    print("gRPC server started on port 50051")
    server.wait_for_termination()

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    populate_db()  # <-- автоматически при старте
    serve()
