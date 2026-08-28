print("===== SERPER_SERVICE.PY LOADED =====")
print(__file__)
import json
import requests
from config import SERPER_API_KEY


def search_serper(query, num_results=10):
    url = "https://google.serper.dev/search"

    payload = json.dumps({
        "q": query,
        "num": num_results
    })

    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            data=payload,
            timeout=30
        )

        response.raise_for_status()

        print("========== SERPER RAW RESPONSE ==========")
        print(response.json())
        print("=========================================")

        return response.json().get("organic", [])

    except Exception as e:
        print("Serper Error:", e)
        return []