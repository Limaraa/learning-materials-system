"""
Модуль создания учётной записи.
Связан с ФТ-3, UC-2, SD-2.
"""

import re


USERS = {}

ALLOWED_ROLES = {
    "студент",
    "преподаватель",
    "администратор",
}


def validate_email(email: str) -> bool:
    pattern = r"[^@\s]+@[^@\s.]+(?:\.[^@\s.]+)+"
    return re.fullmatch(pattern, email) is not None


def create_account(
    last_name: str,
    first_name: str,
    email: str,
    role: str,
) -> dict:

    last_name = last_name.strip()
    first_name = first_name.strip()
    email = email.strip().lower()
    role = role.strip().lower()

    if not last_name or not first_name or not email or not role:
        return {"error": "Заполните все обязательные поля"}

    if not validate_email(email):
        return {"error": "Введите корректный адрес электронной почты"}

    if role not in ALLOWED_ROLES:
        return {"error": "Указана недопустимая роль"}

    if email in USERS:
        return {
            "error": "Учётная запись с таким email уже зарегистрирована"
        }

    user_id = len(USERS) + 1

    USERS[email] = {
        "id": user_id,
        "last_name": last_name,
        "first_name": first_name,
        "email": email,
        "role": role,
        "status": "Активна",
    }

    return {"success": True, "user_id": user_id}


if __name__ == "__main__":
    print("=== Создание учётной записи ===")

    while True:
        last_name = input("Введите фамилию: ")
        first_name = input("Введите имя: ")
        email = input("Введите email: ")
        role = input(
            "Введите роль (студент/преподаватель/администратор): "
        )

        result = create_account(
            last_name, first_name, email, role
        )

        if "error" in result:
            print("Ошибка:", result["error"])
        else:
            print(
                f"Учётная запись создана. ID: {result['user_id']}"
            )
            print("Статус: Активна")

        again = input("Создать ещё одну запись? (да/нет): ")

        if again.strip().lower() != "да":
            break