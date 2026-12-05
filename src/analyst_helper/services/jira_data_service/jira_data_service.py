import os
import requests
from dotenv import load_dotenv

load_dotenv()

def get_data(payload):
    try:
        response = requests.get(os.getenv('JIRA_URL'), params=payload)
        response.raise_for_status()
        return response.json()['issues']
    except requests.exceptions.RequestException as e:
        raise Exception(f"Ошибка при запросе к JIRA: {e}")