import json
import sys
import urllib.error
import urllib.request


API_BASE_URL = "http://127.0.0.1:8000"


SAMPLES = [
    {
        "name": "Plumbing leak",
        "request_text": "My kitchen sink is leaking under the cabinet and water is spreading. I am available tomorrow morning.",
        "expected_priority": "high",
        "expected_skill": "plumbing",
    },
    {
        "name": "HVAC failure",
        "request_text": "The AC stopped working and the apartment is very hot. The tenant is asking for help today.",
        "expected_priority": "high",
        "expected_skill": "hvac",
    },
    {
        "name": "Electrical hazard",
        "request_text": "There is a burning smell from an outlet in the bedroom and I am worried it may be unsafe.",
        "expected_priority": "emergency",
        "expected_skill": "electrical",
    },
]


def request(method, path, payload=None):
    data = None
    headers = {}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(f"{API_BASE_URL}{path}", data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            body = response.read().decode("utf-8")
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8")
        raise RuntimeError(f"{method} {path} failed: {error.code} {detail}") from error


def assert_equal(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: expected {expected!r}, got {actual!r}")


def run_sample(sample):
    intake = {
        "request_text": sample["request_text"],
        "customer_name": "Sample Tenant",
        "property_address": "Unit 4B, Sample Apartment",
        "preferred_time": "Tomorrow morning",
    }

    triage = request("POST", "/api/work-orders/triage", intake)
    assert_equal("priority", triage["priority"], sample["expected_priority"])
    assert_equal("required skill", triage["required_skill"], sample["expected_skill"])

    work_order = request("POST", "/api/work-orders", {**intake, "triage": triage})
    assert_equal("created status", work_order["status"], "triaged")

    recommendation = request("POST", f"/api/work-orders/{work_order['id']}/match-technician")
    technician_id = recommendation["technician"]["id"]
    scheduled_start = recommendation["scheduled_start"]

    schedule = request(
        "POST",
        f"/api/work-orders/{work_order['id']}/schedule",
        {"technician_id": technician_id, "scheduled_start": scheduled_start},
    )
    assert_equal("scheduled status", schedule["work_order"]["status"], "scheduled")

    notifications = request("POST", f"/api/work-orders/{work_order['id']}/notifications")
    assert_equal("notification count", len(notifications["notifications"]), 2)

    return {
        "sample": sample["name"],
        "work_order_id": work_order["id"],
        "priority": triage["priority"],
        "skill": triage["required_skill"],
        "technician": recommendation["technician"]["name"],
        "calendar_event_id": schedule["calendar_event_id"],
        "notifications": len(notifications["notifications"]),
    }


def main():
    health = request("GET", "/api/health")
    assert_equal("health", health["status"], "ok")

    results = [run_sample(sample) for sample in SAMPLES]
    overdue = request("POST", "/api/scheduler/check-overdue")
    work_orders = request("GET", "/api/work-orders")

    print(json.dumps({"results": results, "overdue": overdue, "work_order_count": len(work_orders)}, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"TEST FAILED: {error}", file=sys.stderr)
        sys.exit(1)

