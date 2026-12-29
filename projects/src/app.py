"""Общий программный модуль системы управления учебными материалами."""

import sys
from pathlib import Path
from getpass import getpass
from importlib import import_module

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR))

from modules.authorization.main import authorize, prepare_user, USERS

account_module = import_module("modules.create-account.main")

# Единое хранилище пользователей
account_module.USERS = USERS


def login():
    email = input("Введите логин (email): ")
    password = getpass("Введите пароль: ")

    result = authorize(email, password)

    if "error" in result:
        print("Ошибка:", result["error"])
        return None

    print(f"Успешная авторизация. Роль: {result['role']}")
    return result["role"]


def register_user(current_role):
    if current_role != "администратор":
        print("Ошибка: недостаточно прав доступа")
        return

    last_name = input("Введите фамилию: ")
    first_name = input("Введите имя: ")
    email = input("Введите email: ").strip().lower()
    role = input(
        "Введите роль (студент/преподаватель/администратор): "
    ).strip().lower()
    password = getpass("Назначьте пароль: ")

    if not password.strip():
        print("Ошибка: пароль не может быть пустым")
        return

    auth_data = prepare_user(password, role)

    result = account_module.create_account(
        last_name, first_name, email, role
    )

    if "error" in result:
        print("Ошибка:", result["error"])
        return

    USERS[email].update(auth_data)

    print(f"Учётная запись создана. ID: {result['user_id']}")
    print("Статус: Активна")


def main():
    print("=== Система управления учебными материалами ===")

    current_role = None

    while True:
        if current_role is None:
            print("\n1. Авторизация")
            print("0. Завершение работы")

            choice = input("Выберите действие: ").strip()

            if choice == "1":
                current_role = login()
            elif choice == "0":
                break
            else:
                print("Ошибка: неизвестная команда")

        else:
            print(f"\nТекущая роль: {current_role}")
            print("1. Выход из учётной записи")

            if current_role == "администратор":
                print("2. Создание учётной записи")

            print("0. Завершение работы")

            choice = input("Выберите действие: ").strip()

            if choice == "1":
                current_role = None
                print("Выход выполнен")
            elif choice == "2":
                register_user(current_role)
            elif choice == "0":
                break
            else:
                print("Ошибка: неизвестная команда")


if __name__ == "__main__":
    main()