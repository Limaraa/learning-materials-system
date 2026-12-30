from copy import deepcopy

import pytest
import modules.authorization.main as authorization
from projects.src import app


@pytest.fixture
def shared_users():
    assert app.USERS is authorization.USERS
    assert app.USERS is app.account_module.USERS

    original = deepcopy(app.USERS)

    seed = {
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

    app.USERS.clear()
    app.USERS.update(seed)

    try:
        yield app.USERS
    finally:
        app.USERS.clear()
        app.USERS.update(original)


@pytest.mark.integration
def test_create_and_authorize(
    shared_users, monkeypatch, capsys
):
    email = "pz78.ivanov@example.com"
    password = "Test12345"

    inputs = iter([
        "admin@example.com",
        "Иванов",
        "Иван",
        email,
        "студент",
        email,
    ])

    passwords = iter([
        "admin123",
        password,
        password,
    ])

    monkeypatch.setattr(
        "builtins.input", lambda prompt: next(inputs)
    )
    monkeypatch.setattr(
        app, "getpass", lambda prompt: next(passwords)
    )

    admin_role = app.login()
    assert admin_role == "администратор"

    app.register_user(admin_role)

    assert email in shared_users
    assert len(shared_users) == 5
    assert shared_users[email]["id"] == 5
    assert shared_users[email]["role"] == "студент"
    assert shared_users[email]["status"] == "Активна"
    assert shared_users[email]["password_hash"] != password

    assert app.login() == "студент"

    output = capsys.readouterr().out

    assert "Учётная запись создана. ID: 5" in output
    assert "Статус: Активна" in output
    assert "Успешная авторизация. Роль: студент" in output