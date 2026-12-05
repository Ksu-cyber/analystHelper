import requests
from config_reader import read_query_config

_config = read_query_config()
JIRA_URL = _config.get("query", "jira_url")

def get_data(payload):
    try:
        response = requests.get(JIRA_URL, params=payload)
        response.raise_for_status()
        return response.json()['issues']
    except requests.exceptions.RequestException as e:
        raise Exception(f"Ошибка при запросе к JIRA: {e}")