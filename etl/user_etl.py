import json
import logging
from datetime import datetime
from typing import List, Dict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

ENV = "dev"
OUTPUT_PATH = "users_dev_output.json"


def extract_users() -> List[Dict]:
    return [
        {"id": 1, "name": " biplob ", "email": "BIPLOB@EMAIL.COM"},
        {"id": 2, "name": " alice ", "email": "ALICE@EMAIL.COM"},
        {"id": None, "name": " bob ", "email": "BOB@EMAIL.COM"},
    ]


def transform_users(users: List[Dict]) -> List[Dict]:
    clean = []
    for u in users:
        if u["id"] is None:
            continue
        clean.append({
            "user_id": u["id"],
            "name": u["name"].strip().title(),
            "email": u["email"].lower(),
            "env": ENV,
            "processed_at": datetime.utcnow().isoformat()
        })
    return clean


def load_users(users: List[Dict]):
    with open(OUTPUT_PATH, "w") as f:
        json.dump(users, f, indent=2)


def run_pipeline():
    raw = extract_users()
    clean = transform_users(raw)
    load_users(clean)


if __name__ == "__main__":
    run_pipeline()
