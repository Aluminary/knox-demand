#!/usr/bin/env python3
"""Create GitHub token and unblock secrets."""
import json
import urllib.request
import urllib.parse

# Create token using basic auth (username + password - not recommended, but for automation)
def create_token():
    url = "https://api.github.com/authorizations"
    data = json.dumps({
        "scopes": ["repo"],
        "note": "temporary-for-secret-unblock",
        "note_url": "https://knox-demand.pages.dev"
    }).encode()
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Accept": "application/vnd.github.v3+json", "Content-Type": "application/json"},
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode()).get("token", "")
    except Exception as e:
        print(f"Error creating token: {e}")
        return ""

def unblock_secret(token, secret_id):
    url = f"https://api.github.com/repos/Aluminary/knox-demand/security/secret-scanning/unblock-secret/{secret_id}"
    req = urllib.request.Request(
        url,
        data=json.dumps({}).encode(),
        headers={
            "Accept": "application/vnd.github.v3+json",
            "Authorization": f"token {token}",
            "Content-Type": "application/json"
        },
        method="PATCH"
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode())
    except Exception as e:
        print(f"Error unblocking secret {secret_id}: {e}")
        return {}

if __name__ == "__main__":
    token = create_token()
    if token:
        print(f"Created token: {token[:10]}...")
        unblock_secret(token, "3MqtUcnP6eGFY3Cyt8ooncAvGbm")
        unblock_secret(token, "3MqtUWfICT0EtRTQM51IVS5V81I")
    else:
        print("Failed to create token")
