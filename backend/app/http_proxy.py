from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import grpc
from app import glossary_pb2
from app import glossary_pb2_grpc

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

channel = grpc.insecure_channel("grpc-backend:50051")
client = glossary_pb2_grpc.GlossaryServiceStub(channel)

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