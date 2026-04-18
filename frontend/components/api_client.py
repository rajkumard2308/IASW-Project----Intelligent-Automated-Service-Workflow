import requests
from config import Config

BASE_URL = Config.BACKEND_URL

def submit_request(customer_id, old_name, new_name, file):
    files = {
    "file": (file.name, file.getvalue())
    }

    data = {
        "customer_id": customer_id,
        "old_name": old_name,
        "new_name": new_name
    }

    response = requests.post(
        f"{BASE_URL}/submit",
        data=data,
        files=files
    )

    return response.json()

def get_pending_requests():
    response = requests.get(f"{BASE_URL}/pending")
    return response.json()

def approve_request(request_id, comments):
    response = requests.post(
    f"{BASE_URL}/approve/{request_id}",
    json={"comments": comments}
    )
    try:
        return response.json()
    except:
        return {"error": response.text}

def reject_request(request_id, comments):
    response = requests.post(
    f"{BASE_URL}/reject/{request_id}",
    json={"comments": comments}
    )
    try:
        return response.json()
    except:
        return {"error": response.text}
