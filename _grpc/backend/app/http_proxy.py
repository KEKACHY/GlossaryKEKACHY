from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import grpc
from services.glossary import glossary_pb2, glossary_pb2_grpc
from services.graph import graph_pb2, graph_pb2_grpc

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

channel = grpc.insecure_channel("grpc-backend:50051")
client = glossary_pb2_grpc.GlossaryServiceStub(channel)

graph_channel = grpc.insecure_channel("grpc-graph:50052") 
graph_client = graph_pb2_grpc.GraphServiceStub(graph_channel)

@app.get("/glossaries")
def list_glossaries():
    try:
        response = client.ListGlossaries(glossary_pb2.Empty())
        return [ {"id": g.id, "term": g.term, "definition": g.definition} for g in response.items ]
    except grpc.RpcError as e:
        raise HTTPException(status_code=500, detail=e.details())

@app.get("/glossary/{id}")
def get_glossary(id: int):
    try:
        request = glossary_pb2.GetGlossaryRequest(id=id)
        response = client.GetGlossary(request)
        return {"id": response.id, "term": response.term, "definition": response.definition}
    except grpc.RpcError as e:
        raise HTTPException(status_code=500, detail=e.details())
    
@app.get("/relations")
def list_relations():
    try:
        response = graph_client.ListRelations(graph_pb2.Empty())
        return [{"id": r.id, "source": r.source, "target": r.target, "type": r.type} for r in response.items]
    except grpc.RpcError as e:
        raise HTTPException(status_code=500, detail=e.details())

@app.get("/relation/{id}")
def get_relation(id: int):
    try:
        request = graph_pb2.GetRelationRequest(id=id)
        response = graph_client.GetRelation(request)
        return {"id": response.id, "source": response.source, "target": response.target, "type": response.type}
    except grpc.RpcError as e:
        raise HTTPException(status_code=500, detail=e.details())