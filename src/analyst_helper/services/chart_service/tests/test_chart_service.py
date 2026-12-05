import pytest
from datetime import datetime, timedelta
from src.analyst_helper.services.chart_service.chart_service import *

# Вспомогательная функция для создания issue
def make_issue(created, histories):
    return {
        'fields': {'created': created},
        'changelog': {'histories': histories},
    }

# Вспомогательная функция для создания одного измененния issue в changelog.histories
def make_status_change(created, from_status, to_status):
    return {
        'created': created,
        'items': [{
            'field': 'status',
            'fromString': from_status,
            'toString': to_status,
        }],
    }

# Вспомогательная функция для создания одного измененния с assignee issue в changelog.histories
def make_assignee_change(created, from_user, to_user):
    return {
        'created': created,
        'items': [{
            'field': 'assignee',
            'fromString': from_user,
            'toString': to_user,
        }],
    }

# Тестирование метода get_days_by_statuses
def test_days_by_statuses_single_transition():
    issue = make_issue(
        created='2026-01-01T00:00:00.000+0000',
        histories=[
            make_status_change('2026-01-06T00:00:00.000+0000', 'Open', 'Resolved'),
        ],
    )

    expected_result = {'Open': 5}
    result = get_days_by_statuses(issue)

    assert result == expected_result


def test_days_by_statuses_multiple_transitions():
    issue = make_issue(
        created='2026-01-01T00:00:00.000+0000',
        histories=[
            make_status_change('2026-01-03T00:00:00.000+0000', 'Open', 'In Progress'),
            make_status_change('2026-01-08T00:00:00.000+0000', 'In Progress', 'Resolved'),
            make_status_change('2026-01-10T00:00:00.000+0000', 'Resolved', 'Closed'),
        ],
    )
    result = get_days_by_statuses(issue)

    assert result['Open'] == 2
    assert result['In Progress'] == 5
    assert result['Resolved'] == 2


def test_days_by_statuses_ignores_non_status_changes():
    issue = make_issue(
        created='2026-01-01T00:00:00.000+0000',
        histories=[
            {
                'created': '2026-01-02T00:00:00.000+0000',
                'items': [{'field': 'assignee', 'fromString': None, 'toString': 'Unknown'}],
            },
            make_status_change('2026-01-06T00:00:00.000+0000', 'Open', 'Resolved'),
        ],
    )
    result = get_days_by_statuses(issue)
    assert result == {'Open': 5}


def test_days_by_statuses_no_changes():
    issue = make_issue(
        created='2026-01-01T00:00:00.000+0000',
        histories=[],
    )

    expected_result = {}
    result = get_days_by_statuses(issue)

    assert result == expected_result

# Тестирование метода get_assignee_start_date
def test_assignee_start_date_found():
    issue = make_issue(
        created='2026-01-01T00:00:00.000+0000',
        histories=[
            make_assignee_change('2026-01-05T00:00:00.000+0000', None, 'my user'),
        ],
    )

    expected_result = datetime.strptime('2026-01-05T00:00:00.000+0000', '%Y-%m-%dT%H:%M:%S.%f%z')
    result = get_assignee_start_date('my user', issue)

    assert result == expected_result


def test_assignee_start_date_not_found_returns_created():
    issue = make_issue(
        created='2026-01-01T00:00:00.000+0000',
        histories=[],
    )

    expected_result = datetime.strptime('2026-01-01T00:00:00.000+0000', '%Y-%m-%dT%H:%M:%S.%f%z')
    result = get_assignee_start_date('my user', issue)

    assert result == expected_result


def test_assignee_start_date_other_user_ignored():
    issue = make_issue(
        created='2026-01-01T00:00:00.000+0000',
        histories=[
            make_assignee_change('2026-01-05T00:00:00.000+0000', None, 'alice'),
        ],
    )

    expected_result = datetime.strptime('2026-01-01T00:00:00.000+0000', '%Y-%m-%dT%H:%M:%S.%f%z')
    result = get_assignee_start_date('my user', issue)

    assert result == expected_result