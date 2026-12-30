from copy import deepcopy

import pytest
import modules.authorization.main as authorization


@pytest.fixture(scope="module")
def demo_users():
    return {
        "admin@example.com": authorization.prepare_user(
            "admin123", "администратор"
        ),
        "student@example.com": authorization.prepare_user(
            "pass123", "студент"
        ),
        "teacher@example.com": authorization.prepare_user(
            "pass456", "преподаватель"
        ),
        "blocked@example.com": authorization.prepare_user(
            "pass789", "студент", True
        ),
    }


@pytest.fixture
def auth_users(monkeypatch, demo_users):
    monkeypatch.setattr(
        authorization, "USERS", deepcopy(demo_users)
    )


@pytest.mark.smoke
@pytest.mark.parametrize(
    "email,password,expected_role",
    [
        ("admin@example.com", "admin123", "администратор"),
        ("student@example.com", "pass123", "студент"),
        ("teacher@example.com", "pass456", "преподаватель"),
    ],
    ids=["TC-01", "TC-02", "TC-03"],
)
def test_authorize_success(
    auth_users, email, password, expected_role
):
    result = authorization.authorize(email, password)

    assert result == {
        "success": True,
        "role": expected_role,
    }


@pytest.mark.parametrize(
    "email,password",
    [
        ("student@example.com", "wrong"),
        ("unknown@example.com", "123456"),
    ],
    ids=["TC-04", "TC-05"],
)
def test_authorize_invalid_credentials(
    auth_users, email, password
):
    result = authorization.authorize(email, password)

    assert result == {
        "error": "Неверный логин или пароль"
    }


def test_authorize_empty_fields(auth_users):
    result = authorization.authorize("", "")

    assert result == {
        "error": "Заполните все обязательные поля"
    }


def test_authorize_blocked_user(auth_users):
    result = authorization.authorize(
        "blocked@example.com", "pass789"
    )

    assert result == {
        "error": (
            "Учётная запись заблокирована. "
            "Обратитесь к администратору"
        )
    }