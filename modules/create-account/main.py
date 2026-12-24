"""
Модуль создания учётной записи.
Связан с ФТ-3, UC-2, SD-2.
"""

USERS = {}

def validate_email(email: str) -> bool:
    if "@" not in email or "." not in email.split("@")[-1]:
        return False
    return True

def create_account(last_name: str, first_name: str, email: str, role: str) -> dict:
    if not last_name or not first_name or not email or not role:
        return {"error": "Заполните все обязательные поля"}

    if not validate_email(email):
        return {"error": "Введите корректный адрес электронной почты"}

    if email in USERS:
        return {"error": "Учётная запись с таким email уже зарегистрирована"}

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
    last_name = input("Введите фамилию: ")
    first_name = input("Введите имя: ")
    email = input("Введите email: ")
    role = input("Введите роль (студент/преподаватель/администратор): ")

    result = create_account(last_name, first_name, email, role)
    print("Результат:", result)