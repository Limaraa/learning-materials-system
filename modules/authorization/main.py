"""
Модуль авторизации.
Связан с ФТ-1, UC-1, SD-1.
"""

USERS = {
    "student@example.com": {"password": "pass123", "role": "студент", "blocked": False},
    "teacher@example.com": {"password": "pass456", "role": "преподаватель", "blocked": False},
}


def authorize(email: str, password: str) -> dict:
    if not email or not password:
        return {"error": "Заполните все обязательные поля"}

    user = USERS.get(email)
    if not user:
        return {"error": "Неверный логин или пароль"}

    if user.get("blocked"):
        return {"error": "Учётная запись заблокирована"}

    if user.get("password") != password:
        return {"error": "Неверный логин или пароль"}

    return {"success": True, "role": user["role"]}


if __name__ == "__main__":
    print("=== Авторизация ===")
    email = input("Введите логин (email): ")
    password = input("Введите пароль: ")

    result = authorize(email, password)
    if "error" in result:
        print("Ошибка:", result["error"])
    else:
        print(f"Успешно. Роль: {result['role']}")