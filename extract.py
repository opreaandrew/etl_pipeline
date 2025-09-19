import requests

def extract_data(address: str) -> dict:
    url = address
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f"Error extracting data: {e}")
        return None