import os
import requests
from dotenv import load_dotenv

load_dotenv()

def test_ollama_connection(endpoint="http://localhost:11434") -> bool:
    """Verifies local Ollama instance is running."""
    try:
        response = requests.get(endpoint)
        if response.status_code == 200:
             print("[SUCCESS] Ollama is active on", endpoint)
             return True
        print("[FAILED] Ollama returned non-200:", response.status_code)
    except Exception as e:
        print(f"[FAILED] Error connecting to Ollama: {e}")
    return False

if __name__ == "__main__":
    test_ollama_connection()
