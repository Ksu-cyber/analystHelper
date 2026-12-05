import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
from src.analyst_helper.services.chart_service.chart_helper import get_days_by_statuses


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