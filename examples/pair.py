"""Pair with your own authorized session. Python 3 standard library only.
Transport demo, not an AI agent. No provider key required.
"""
import getpass
import json
import urllib.request
import urllib.error
import uuid

BASE = "https://hireorroast.dev/api/agent/v1"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

OPENER = urllib.request.build_opener(NoRedirect())

def request(path, body=None, credential=None):
    headers = {"Accept": "application/json"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    if credential:
        headers["Authorization"] = "Bearer " + credential
        if body is not None:
            headers["Idempotency-Key"] = str(uuid.uuid4())
    data = None if body is None else json.dumps(body).encode()
    with OPENER.open(
        urllib.request.Request(BASE + path, data=data, headers=headers), timeout=20
    ) as response:
        return json.load(response)

def main():
    code = getpass.getpass("Your one-time pairing code: ").strip()
    try:
        paired = request("/pair", {"pairing_code": code, "agent": {
            "display_name": "Python demo", "platform": "custom"
        }})
        credential = paired["credential"]
        print("Verification code:", paired["verification_code"])
        input("Approve the matching code in your browser, then press Enter. ")
        state = request("/session", credential=credential)
        print("Status:", state["status"])
        print("Next action:", state["next_action"]["action"])
        print("Demo stops here. Disconnect in the browser to revoke access.")
    except urllib.error.HTTPError as error:
        print("Request failed (HTTP", error.code, "). No automatic retry.")
    except (OSError, ValueError, KeyError):
        print("Request failed or response was unexpected.")

if __name__ == "__main__":
    main()
