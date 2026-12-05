from config_reader import read_query_config

# Параметры для запроса к api Jira
_config = read_query_config()
PROJECT = _config.get("query", "project")
MAX_RESULTS = _config.getint("query", "max_results")
STATUSES = _config.get("query", "closed_statuses")

QUERIES = {
    1: {
        'jql': f'project={PROJECT} AND status IN ({STATUSES}) ORDER BY createdDate',
        'maxResults': MAX_RESULTS,
        'expand': 'changelog',
        'fields': 'created,resolutiondate'
    },
    2: {
        'jql': f'project={PROJECT} AND status IN ({STATUSES})',
        'maxResults': MAX_RESULTS,
        'expand': 'changelog',
        'fields': 'created,resolutiondate'
    },
    3: {
        'jql': f'project={PROJECT} AND status IN (Open, Resolved)',
        'maxResults': MAX_RESULTS,
        'fields': 'created,resolutiondate'
    },
    4: {
        'jql': f'project={PROJECT} AND (assignee IS NOT EMPTY OR reporter IS NOT EMPTY)',
        'maxResults': MAX_RESULTS,
        'fields': 'assignee,reporter'
    },
    6: {
        'jql': f'project={PROJECT} AND status IN ({STATUSES})',
        'maxResults': MAX_RESULTS,
        'fields': 'priority'
    }
}

def get_query(task_number, username=None):
    match task_number:
        case 1 | 2 | 3 | 4 | 6:
            return QUERIES[task_number]
        case 5:
            if not username:
                raise ValueError("Для задания 5 нужно указать username")
            return query_for_user(username)
        case _:
            raise ValueError(f"Неизвестный номер задания: {task_number}")

# Задание 5
def query_for_user(username):
    return {
        'jql': f'project={PROJECT} AND status IN ({STATUSES}) AND assignee="{username}"',
        'maxResults': MAX_RESULTS,
        'expand': 'changelog',
        'fields': 'created,resolutiondate'
    }