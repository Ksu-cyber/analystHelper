from collections import defaultdict
import matplotlib.pyplot as plt
from datetime import datetime
from src.analyst_helper.services.chart_service.chart_helper import get_days_by_statuses, get_assignee_start_date


# Построение графика с распределением задач по количеству потраченных дней
# Для подсчёта потраченного времени находим разницу значений поля resolved_date и created_date
def task_1(issues):
    spent_days = []
    for issue in issues:
        created_date = datetime.strptime(issue['fields']['created'], '%Y-%m-%dT%H:%M:%S.%f%z')
        resolved_date = datetime.strptime(issue['fields']['resolutiondate'], '%Y-%m-%dT%H:%M:%S.%f%z')
        open_days = (resolved_date - created_date).days
        spent_days.append(open_days)

    plt.hist(spent_days, bins=30, color='#c8a8e6', edgecolor='#5a4e66')
    plt.grid(axis='y', alpha=0.3)
    plt.title('Задание 1. Потраченные дни на решение задачи')
    plt.xlabel('Количество дней в открытом состоянии')
    plt.ylabel('Количество задач')
    plt.show()


# Построение графиков с распределением задач по количеству проведенных дней в определенном статусе
def task_2(issues):
    statuses_data ={}

    for issue in issues:
        days_by_statuses = get_days_by_statuses(issue)

        for status, days_spent in days_by_statuses.items():
            if status in statuses_data:
                statuses_data[status].append(days_spent)
            else:
                statuses_data[status] = [days_spent]

    for status, days in statuses_data.items():
        plt.hist(days, bins=40, color='#c8a8e6', edgecolor='#5a4e66')
        plt.grid(axis='y', alpha=0.3)
        plt.xlabel('Количество дней')
        plt.ylabel('Количество задач')
        plt.title(f'Распределение времени в состоянии {status}')
        plt.show()


# Построение графика, покзывающего количество открытых и закрытых задач по дня и их накопительного эффекта
def task_3(issues):
    created_dates = defaultdict(int)
    resolved_dates = defaultdict(int)

    for issue in issues:
        created_date = datetime.strptime(issue['fields']['created'], '%Y-%m-%dT%H:%M:%S.%f%z').date()
        created_dates[created_date] += 1

        if issue['fields']['resolutiondate']:
            resolved_date = datetime.strptime(issue['fields']['resolutiondate'], '%Y-%m-%dT%H:%M:%S.%f%z').date()
            resolved_dates[resolved_date] += 1

    # Все уникальные отсортированные даты
    all_dates = sorted(set(created_dates.keys()) | set(resolved_dates.keys()))

    # Накопительные суммы
    created_cumulative = []
    resolved_cumulative = []

    # Счётчики для промежуточной суммы задач
    created_task_count = 0
    resolved_task_count = 0

    # Накопительные значения для каждой даты из all_dates
    for date in all_dates:
        created_task_count += created_dates.get(date, 0)
        resolved_task_count += resolved_dates.get(date, 0)
        created_cumulative.append(created_task_count)
        resolved_cumulative.append(resolved_task_count)

    # Обычные (не накопительные) значения для каждой даты из all_dates
    created_daily = [created_dates.get(date, 0) for date in all_dates]
    resolved_daily = [resolved_dates.get(date, 0) for date in all_dates]

    plt.figure(figsize=(10, 6))

    plt.plot(all_dates, created_daily, label='Количество заведенных задач (в день)', color='#95ab97')
    plt.plot(all_dates, created_cumulative, label='Накопительный итог заведенных задач', color='#95ab97',
             linestyle='dashed')

    plt.plot(all_dates, resolved_daily, label='Количество закрытых задач (в день)', color='#d48ca5')
    plt.plot(all_dates, resolved_cumulative, label='Накопительный итог закрытых задач', color='#d48ca5',
             linestyle='dashed')

    plt.xlabel('Дата')
    plt.ylabel('Количество задач')
    plt.title('График заведенных и закрытых задач с накопительным итогом')
    plt.legend()
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()


# Построение графика топ-30 юзеров по количеству задач, в которых он числится ассайнером и репортером
def task_4(issues):
    user_task_count = defaultdict(int)

    for issue in issues:
        assignee = issue['fields']['assignee']
        if assignee:
            assignee_name = assignee['displayName']
            user_task_count[assignee_name] += 1

        reporter = issue['fields']['reporter']
        if reporter:
            reporter_name = reporter['displayName']
            user_task_count[reporter_name] += 1

    # Сортируем по количеству задач (по убыванию) и берём первые 30
    top_30_users = sorted(
        user_task_count.items(), # Получаем пары ключ-значение (имя - кол-во задач)
        key=lambda item: item[1], # Сортируем по кол-во задач
        reverse=True # По убыванию
    )[:30]

    names = [name for name, count in top_30_users]
    counts = [count for name, count in top_30_users]

    names.reverse()
    counts.reverse()

    plt.figure(figsize=(10, 8))
    plt.barh(names, counts, color='#c8a8e6', edgecolor='#5a4e66')
    plt.grid(axis='x', alpha=0.3)
    plt.xlabel('Количество задач')
    plt.ylabel('Пользователь')
    plt.title('Топ-30 пользователей по количеству задач')
    plt.tight_layout()
    plt.show()


# Построение распределение задач по затраченным дням для определенного пользователя
def task_5(issues, username):
    issue_count_by_spent_days = defaultdict(int)

    for issue in issues:
        start_date = get_assignee_start_date(username, issue)
        closed_date = datetime.strptime(issue['fields']['resolutiondate'], '%Y-%m-%dT%H:%M:%S.%f%z')

        issue_spent_days = (closed_date - start_date).days
        issue_count_by_spent_days[issue_spent_days] += 1

    spent_days = [spent_days for spent_days, count in issue_count_by_spent_days.items()]
    count = [count for spent_days, count in issue_count_by_spent_days.items()]

    plt.figure(figsize=(10, 6))
    plt.bar(spent_days, count, color='#c8a8e6', edgecolor='#5a4e66')
    plt.xlabel(f'Затраченные дни на выполнение задачи')
    plt.ylabel('Количество задач')
    plt.title(f'Гистограмма времени выполнения задач пользователя {username}')
    plt.grid(axis='y', alpha=0.3)
    plt.show()


# Построение распределение задач по приоритетам
def task_6(issues):
    issue_count_by_priority = defaultdict(int)

    for issue in issues:
        priority_name = issue['fields']['priority']['name']
        issue_count_by_priority[priority_name] += 1

    priority = [priority for priority, count in issue_count_by_priority.items()]
    count = [count for priority, count in issue_count_by_priority.items()]

    plt.figure(figsize=(10, 6))
    plt.bar(priority, count, color='#c8a8e6', edgecolor='#5a4e66')
    plt.xlabel(f'Приоритет')
    plt.ylabel('Количество задач')
    plt.title('Распределение задач по приоритетам')
    plt.grid(axis='y', alpha=0.3)
    plt.show()
