# Параметры для запроса к api Jira
PROJECT = "KAFKA"
MAX_RESULTS = 1000
STATUSES = "Closed, Resolved"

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

def get_query(task_number, statuses=None, username=None):
    match task_number:
        case 1 | 2 | 4 | 6:
            return QUERIES[task_number]
        case 3:
            return query_for_open_resolved_issues(statuses)
        case 5:
            if not username:
                raise ValueError("Для задания 5 нужно указать username")
            return query_for_user(username)
        case _:
            raise ValueError(f"Неизвестный номер задания: {task_number}")

# Задание 3
def query_for_open_resolved_issues(statuses):
    return {
        'jql': f'project={PROJECT} AND status IN ({statuses}) ',
        'maxResults': MAX_RESULTS,
        'fields': 'created,resolutiondate'
    }

# Задание 5
def query_for_user(username):
    return {
        'jql': f'project={PROJECT} AND status IN ({STATUSES}) AND assignee="{username}"',
        'maxResults': MAX_RESULTS,
        'expand': 'changelog',
        'fields': 'created,resolutiondate'
    }