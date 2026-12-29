"""Общий программный модуль системы управления учебными материалами."""

import sys
from pathlib import Path
from importlib import import_module

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR))

account_module = import_module("modules.create-account.main")


def register_user():
    last_name = input("Введите фамилию: ")
    first_name = input("Введите имя: ")
    email = input("Введите email: ")
    role = input(
        "Введите роль (студент/преподаватель/администратор): "
    )

    result = account_module.create_account(
        last_name, first_name, email, role
    )

    if "error" in result:
        print("Ошибка:", result["error"])
    else:
        print(f"Учётная запись создана. ID: {result['user_id']}")
        print("Статус: Активна")


def main():
    print("=== Система управления учебными материалами: создание учётной записи ===")

    while True:
        print("\n1. Создание учётной записи")
        print("0. Завершение работы")

        choice = input("Выберите действие: ").strip()

        if choice == "1":
            register_user()
        elif choice == "0":
            break
        else:
            print("Ошибка: неизвестная команда")


if __name__ == "__main__":
    main()