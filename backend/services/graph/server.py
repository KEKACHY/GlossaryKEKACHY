# services/graph/server.py
from concurrent import futures
import grpc
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from services.graph import graph_pb2
from services.graph import graph_pb2_grpc
from app.initial_data import RELATIONS

# --- SQLAlchemy setup ---
SQLALCHEMY_DATABASE_URL = "sqlite:///./graph.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class RelationModel(Base):
    __tablename__ = "relations"
    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, index=True)
    target = Column(String, index=True)
    type = Column(String)

# --- gRPC Service ---
class GraphService(graph_pb2_grpc.GraphServiceServicer):

    def GetRelation(self, request, context):
        db: Session = SessionLocal()
        relation = db.query(RelationModel).filter(RelationModel.id == request.id).first()
        db.close()
        if relation:
            return graph_pb2.Relation(
                id=relation.id,
                source=relation.source,
                target=relation.target,
                type=relation.type
            )
        else:
            context.set_code(grpc.StatusCode.NOT_FOUND)
            context.set_details("Relation not found")
            return graph_pb2.Relation()

    def ListRelations(self, request, context):
        db: Session = SessionLocal()
        relations = db.query(RelationModel).all()
        db.close()
        items = [
            graph_pb2.Relation(
                id=r.id,
                source=r.source,
                target=r.target,
                type=r.type
            ) for r in relations
        ]
        return graph_pb2.Relations(items=items)

def populate_db():
    db: Session = SessionLocal()
    if db.query(RelationModel).first():
        db.close()
        return
    for entry in RELATIONS:
        r = RelationModel(source=entry["source"], target=entry["target"], type=entry["type"])
        db.add(r)
    db.commit()
    db.close()
    print("Graph database populated")

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    graph_pb2_grpc.add_GraphServiceServicer_to_server(GraphService(), server)
    server.add_insecure_port("0.0.0.0:50052")
    server.start()
    print("Graph gRPC server started on port 50052")
    server.wait_for_termination()

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    populate_db()  # автоматически при старте
    serve()