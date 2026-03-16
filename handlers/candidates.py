import json
from services.ats_client import ATSClient
from utils.response import ok, error

ats = ATSClient()

def create_candidate(event, context):
    try:
        body = json.loads(event["body"])
    except:
        return error("Invalid JSON body")

    required = ["name", "email", "phone", "resume_url", "job_id"]
    for field in required:
        if field not in body:
            return error(f"Missing required field: {field}")

    # create candidate
    candidate = ats.create_candidate(body)

    # attach to job
    application = ats.attach_candidate_to_job(candidate["id"], body["job_id"])

    return ok({
        "candidate": candidate,
        "application": application
    })