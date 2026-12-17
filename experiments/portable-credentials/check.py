"""Check only the local synthetic fixtures. This is not a general verifier."""
import base64
import hashlib
import json
from datetime import datetime
from pathlib import Path

import jwt
from jsonschema import Draft201909Validator, FormatChecker

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

schema = Path("schema.json").read_bytes()
assert hashlib.sha256(schema).hexdigest() == "b7358e895f492e74055dc6bfc7ffc420d0e497f90c4579fb83d9519b86d393ea"
validator = Draft201909Validator(json.loads(schema), format_checker=FormatChecker())
issuer_key = Path("issuer.pem").read_bytes()


def signed(token):
    return jwt.decode(token, issuer_key, algorithms=["RS256"], issuer="https://school.example")


token = Path("badge.jwt").read_text()
badge = signed(token)
validator.validate(badge)
assert badge["iss"] == badge["issuer"]["id"]
assert badge["sub"] == badge["credentialSubject"]["id"] == "https://school.example/learners/42"
assert badge["jti"] == badge["id"]
assert badge["nbf"] == datetime.fromisoformat(badge["validFrom"]).timestamp()
assert badge["credentialSubject"]["achievement"]["name"] == "Spreadsheet basics"

# Removing even an optional field can leave valid JSON with a broken signature.
del badge["issuer"]["name"]
validator.validate(badge)
header, _, signature = token.split(".")
edited = base64.urlsafe_b64encode(json.dumps(badge).encode()).rstrip(b"=").decode()
try:
    signed(f"{header}.{edited}.{signature}")
except jwt.InvalidSignatureError:
    print("Badge payload passed schema and signature checks. Edited copy passed only schema.")
else:
    raise AssertionError("Edited badge was accepted")

# Cross-check the single flat disclosure with a separate JWT implementation.
envelope, disclosure, end = Path("pass.sd-jwt").read_text().split("~")
assert end == ""
claims = signed(envelope)
assert claims.pop("_sd_alg", "sha-256") == "sha-256"
digests = claims.pop("_sd")
assert claims == {"iss": badge["iss"], "sub": badge["sub"], "skill": "Spreadsheet basics"}
digest = hashlib.sha256(disclosure.encode("ascii")).digest()
assert base64.urlsafe_b64encode(digest).rstrip(b"=").decode() in digests
_, field, value = json.loads(base64.urlsafe_b64decode(disclosure + "=" * (-len(disclosure) % 4)))
assert field == "passed" and value is True
print("Independent check matched the signed digest for passed=true. No score or email sent.")
