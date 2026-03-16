import os
import uuid

class ATSClient:
    def __init__(self):
        self.api_key = os.getenv("ATS_API_KEY")
        self.base_url = os.getenv("ATS_BASE_URL")

        # mock in-memory db
        self.jobs = [
            {"id": "1", "title": "Backend Developer", "location": "Remote", "status": "OPEN"},
            {"id": "2", "title": "DevOps Engineer", "location": "Delhi", "status": "OPEN"},
        ]

        self.candidates = []
        self.applications = []

    def list_jobs(self):
        return self.jobs

    def create_candidate(self, data):
        candidate_id = str(uuid.uuid4())
        data["id"] = candidate_id
        self.candidates.append(data)
        return data

    def attach_candidate_to_job(self, candidate_id, job_id):
        entry = {
            "id": str(uuid.uuid4()),
            "candidate_id": candidate_id,
            "job_id": job_id,
            "status": "APPLIED"
        }
        self.applications.append(entry)
        return entry

    def get_applications(self, job_id):
        return [a for a in self.applications if a["job_id"] == job_id]