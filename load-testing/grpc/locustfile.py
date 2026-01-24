import time
import grpc
from locust import User, task, between

from _grpc.backend.services.glossary.glossary_pb2 import GetGlossaryRequest, Empty
from _grpc.backend.services.glossary.glossary_pb2_grpc import GlossaryServiceStub


class GrpcUser(User):
    host = "localhost:50051"  
    wait_time = between(1, 2)

    def on_start(self):
        self.channel = grpc.insecure_channel(self.host)
        self.stub = GlossaryServiceStub(self.channel)

    @task(2)
    def get_glossary(self):
        start = time.time()
        try:
            response = self.stub.GetGlossary(
                GetGlossaryRequest(id=1)
            )
            elapsed = int((time.time() - start) * 1000)

            self.environment.events.request.fire(
                request_type="grpc",
                name="GetGlossary",
                response_time=elapsed,
                response_length=1,
                response=response,
                exception=None,
                context=None,
            )
        except Exception as e:
            elapsed = int((time.time() - start) * 1000)
            self.environment.events.request.fire(
                request_type="grpc",
                name="GetGlossary",
                response_time=elapsed,
                response_length=0,
                response=None,
                exception=e,
                context=None,
            )

    @task(1)
    def list_glossaries(self):
        start = time.time()
        try:
            response = self.stub.ListGlossaries(Empty())
            elapsed = int((time.time() - start) * 1000)

            self.environment.events.request.fire(
                request_type="grpc",
                name="ListGlossaries",
                response_time=elapsed,
                response_length=len(response.items),
                response=response,
                exception=None,
                context=None,
            )
        except Exception as e:
            elapsed = int((time.time() - start) * 1000)
            self.environment.events.request.fire(
                request_type="grpc",
                name="ListGlossaries",
                response_time=elapsed,
                response_length=0,
                response=None,
                exception=e,
                context=None,
            )
