from services.ats_client import ATSClient
from utils.response import ok, error

ats = ATSClient()

def get_applications(event, context):
    params = event.get("queryStringParameters") or {}

    job_id = params.get("job_id")
    if not job_id:
        return error("Missing job_id")

    apps = ats.get_applications(job_id)
    return ok(apps)