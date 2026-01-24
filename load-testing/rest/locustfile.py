from locust import HttpUser, task, between
from urllib.parse import quote

class RestGlossaryUser(HttpUser):
    host = "http://localhost:8000"
    wait_time = between(1, 3)

    @task(3)
    def get_terms(self):
        self.client.get("/glossaries")

    @task(1)
    def get_term_by_id(self):
        term = "ВКР"
        self.client.get(f"/glossaries/{quote(term)}")