"""Общий программный модуль системы управления учебными материалами."""

import sys
from pathlib import Path
from getpass import getpass

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR))

from modules.authorization.main import authorize


def login():
    email = input("Введите логин (email): ")
    password = getpass("Введите пароль: ")

    result = authorize(email, password)

    if "error" in result:
        print("Ошибка:", result["error"])
        return None

    print(f"Успешная авторизация. Роль: {result['role']}")
    return result["role"]


def main():
    print("=== Система управления учебными материалами: авторизация ===")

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
            print("0. Завершение работы")

            choice = input("Выберите действие: ").strip()

            if choice == "1":
                current_role = None
                print("Выход выполнен")
            elif choice == "0":
                break
            else:
                print("Ошибка: неизвестная команда")


if __name__ == "__main__":
    main()