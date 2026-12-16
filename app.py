import requests

API = "https://api.pr.social/api/v1"
TOKEN = "YOUR_TOKEN"

r = requests.get(f"{API}/services", params={"api_token": TOKEN}, timeout=30)
data = r.json()
print(len(data.get("services", [])), "services open")
