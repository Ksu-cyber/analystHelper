import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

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
