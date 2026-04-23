import requests
import json
from config import OLLAMA_URL, MODEL_NAME


def call_llm(messages, tools=None):
    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "tools": tools,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code != 200:
        raise Exception(f"LLM request failed with status {response.status_code}: {response.text}")

    return response.json()
