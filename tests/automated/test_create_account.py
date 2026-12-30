from copy import deepcopy
from importlib import import_module

import pytest


account = import_module("modules.create-account.main")
EMAIL = "pz78.ivanov@example.com"


@pytest.fixture
def account_users(monkeypatch):
    users = {
        "student@example.com": {"id": 1},
        "teacher@example.com": {"id": 2},
        "admin@example.com": {"id": 3},
        "blocked@example.com": {"id": 4},
    }

    monkeypatch.setattr(account, "USERS", users)
    return users


@pytest.mark.smoke
def test_create_account_success(account_users):
    result = account.create_account(
        "Иванов", "Иван", EMAIL, "студент"
    )

    assert result == {
        "success": True,
        "user_id": 5,
    }

    assert account_users[EMAIL] == {
        "id": 5,
        "last_name": "Иванов",
        "first_name": "Иван",
        "email": EMAIL,
        "role": "студент",
        "status": "Активна",
    }

    assert len(account_users) == 5


def test_create_account_duplicate_email(account_users):
    account_users[EMAIL] = {
        "id": 5,
        "last_name": "Иванов",
        "first_name": "Иван",
        "email": EMAIL,
        "role": "студент",
        "status": "Активна",
    }

    before = deepcopy(account_users)

    result = account.create_account(
        "Петров", "Пётр", EMAIL, "студент"
    )

    assert result == {
        "error": "Учётная запись с таким email уже зарегистрирована"
    }
    assert account_users == before


def test_create_account_invalid_email(account_users):
    before = deepcopy(account_users)

    result = account.create_account(
        "Петров", "Пётр", "ivanov@", "студент"
    )

    assert result == {
        "error": "Введите корректный адрес электронной почты"
    }
    assert account_users == before


def test_create_account_invalid_role(account_users):
    before = deepcopy(account_users)

    result = account.create_account(
        "Сидоров", "Сергей",
        "pz78.sidorov@example.com", "гость"
    )

    assert result == {
        "error": "Указана недопустимая роль"
    }
    assert account_users == before


def test_create_account_empty_field(account_users):
    before = deepcopy(account_users)

    result = account.create_account(
        "", "Алексей",
        "pz78.alexeev@example.com", "студент"
    )

    assert result == {
        "error": "Заполните все обязательные поля"
    }
    assert account_users == before