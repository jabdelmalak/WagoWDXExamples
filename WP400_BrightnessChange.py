import requests
from requests.auth import HTTPBasicAuth

# ============================================================
# Configuration
# ============================================================
USERNAME = "admin"
PASSWORD = "wago"
IP_ADDRESS = "192.168.1.25"

PARAMETER_ID = "0-0-display-brightness-backlight"
url = f"https://{IP_ADDRESS}/wda/parameters/{PARAMETER_ID}"

JSON_HEADERS = {
    "Content-Type": "application/vnd.api+json",
    "Accept": "application/vnd.api+json"
}

# ============================================================
# Session setup
# ============================================================
requests.packages.urllib3.disable_warnings()

session = requests.Session()
session.auth = HTTPBasicAuth(USERNAME, PASSWORD)
session.verify = False
session.headers.update(JSON_HEADERS)

# ============================================================
# PATCH Request 
# ============================================================
payload = {
    "data": {
        "id": PARAMETER_ID,
        "type": "parameters",
        "attributes": {
            "value": 50 #this value relates to the brightness setting
        }
    }
}

try:
    response = session.patch(url, json=payload, timeout=10) #Needs to be a patch because it's housed in a parameter
    response.raise_for_status()

    print("Status Code:", response.status_code)
    if response.text:
        print("Response Data:", response.json())
    else:
        print("Brightness updated successfully.")

except requests.exceptions.RequestException as e:
    print("Request failed:", e)
    if e.response is not None:
        print("Server error details:", e.response.text)
