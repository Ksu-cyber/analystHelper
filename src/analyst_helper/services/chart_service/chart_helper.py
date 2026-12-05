from datetime import datetime, timedelta


# Вспомогательная функция для определения у задачи количества дней, проведенных в том или ином статусе
def get_days_by_statuses(issue):
    changelog_histories = issue['changelog']['histories']
    statuses_spent_time = {}

    previous_date = datetime.strptime(issue['fields']['created'], '%Y-%m-%dT%H:%M:%S.%f%z')

    for history in changelog_histories:
        for item in history['items']:
            if item['field'] != 'status':
                continue

            current_date = datetime.strptime(history['created'], '%Y-%m-%dT%H:%M:%S.%f%z')
            spent_time = (current_date - previous_date).days

            from_status = item['fromString']

            if from_status in statuses_spent_time:
                statuses_spent_time[from_status] += spent_time
            else:
                statuses_spent_time[from_status] = spent_time

            previous_date = current_date

    return statuses_spent_time


# Вспомогательная функция для получения стартовой даты, когда assignee пользователь начал работу над задачей
def get_assignee_start_date(assignee, issue):
    created_date = datetime.strptime(issue['fields']['created'], '%Y-%m-%dT%H:%M:%S.%f%z')
    changelog_histories = issue['changelog']['histories']

    for history in changelog_histories:
        for item in history['items']:
            if item['field'] == 'assignee' and item['toString'] == assignee:
                assignee_start_date = datetime.strptime(history['created'], '%Y-%m-%dT%H:%M:%S.%f%z')
                return assignee_start_date

    return created_date