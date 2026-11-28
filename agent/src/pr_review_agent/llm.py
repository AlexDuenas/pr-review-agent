import hashlib
import json

def fingerprint(request: dict) -> str:
    text = json.dumps(request, sort_keys=True)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]