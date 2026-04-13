import requests
from config import GOOGLE_SCRIPT_URL

def update_sheet(tag, field):
    requests.post(GOOGLE_SCRIPT_URL, json={
        "tag": tag,
        "field": field
    })