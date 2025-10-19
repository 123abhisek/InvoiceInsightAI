import requests
import json
from config import API_URL, API_TOKEN

headers = {"Authorization": f"Bearer {API_TOKEN}"}

def extract_json_from_text(invoice_text):
    prompt = f"Extract all possible information from this invoice and return as JSON:\n{invoice_text}"
    payload = {"inputs": prompt}

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    try:
        text_output = result[0]['generated_text'] if isinstance(result, list) else result
        json_output = json.loads(text_output)
    except Exception as e:
        json_output = {"error": str(e), "raw_output": result}
    return json_output
