import os
import requests
from dotenv import load_dotenv

load_dotenv()

def test_jira_connection(jira_url: str, email: str, token: str) -> bool:
    """Verifies connection to Jira REST API."""
    url = f"{jira_url.rstrip('/')}/rest/api/2/myself"
    response = requests.get(url, auth=(email, token))
    
    if response.status_code == 200:
        print("[SUCCESS] Verified Jira API Access")
        return True
    
    print(f"[FAILED] Jira returned {response.status_code}: {response.text}")
    return False

if __name__ == "__main__":
    test_jira_connection(
        os.getenv("JIRA_URL", ""),
        os.getenv("JIRA_EMAIL", ""),
        os.getenv("JIRA_TOKEN", "")
    )
