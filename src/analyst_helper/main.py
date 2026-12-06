from services.jira_data_service.jira_data_service import get_data
from src.analyst_helper.services.chart_service.chart_service import *
from src.analyst_helper.services.jira_data_service.queries.queries import get_query
import sys

def main():
    is_running = True

    while is_running:
        choice = input("Выберите номер задачи (1 – 6 или 0 для выхода): ")

        match choice:
            case "1":
                params = get_query(1)
                data = get_data(params)
                task_1(data)
            case "2":
                params = get_query(2)
                data = get_data(params)
                task_2(data)
            case "3":
                params = get_query(3)
                data = get_data(params)
                task_3(data)
            case "4":
                params = get_query(4)
                data = get_data(params)
                task_4(data)
            case "5":
                username = input("\nВведите имя пользователя: ")
                params = get_query(5, username=username)
                data = get_data(params)
                task_5(data, username)
            case "6":
                params = get_query(6)
                data = get_data(params)
                task_6(data)
            case "0":
                sys.exit()

            case _:
                print("Неверный выбор задачи. Пожалуйста, выберите 1, 2, 3, 4, 5 или 6.")


if __name__ == "__main__":
    main()