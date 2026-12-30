"""
Модуль авторизации.
Связан с ФТ-1, UC-1, SD-1.
"""

import hashlib
import hmac
import secrets


def hash_password(password: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        600_000,
    ).hex()


def prepare_user(password: str, role: str, blocked: bool = False) -> dict:
    salt = secrets.token_hex(16)

    return {
        "password_hash": hash_password(password, salt),
        "salt": salt,
        "role": role,
        "blocked": blocked,
    }


# Демонстрационные учётные записи
USERS = {
    "student@example.com": prepare_user("pass123", "студент"),
    "teacher@example.com": prepare_user("pass456", "преподаватель"),
    "admin@example.com": prepare_user("admin123", "администратор"),
    "blocked@example.com": prepare_user("pass789", "студент", True),
}


def authorize(email: str, password: str) -> dict:
    email = email.strip().lower()

    if not email or not password:
        return {"error": "Заполните все обязательные поля"}

    user = USERS.get(email)

    if not user:
        return {"error": "Неверный логин или пароль"}

    if user["blocked"]:
        return {"error": "Учётная запись заблокирована. Обратитесь к администратору"}

    password_hash = hash_password(password, user["salt"])

    if not hmac.compare_digest(user["password_hash"], password_hash):
        return {"error": "Неверный логин или пароль"}

    return {
        "success": True,
        "role": user["role"],
    }


if __name__ == "__main__":
    print("=== Авторизация ===")

    email = input("Введите логин (email): ")
    password = input("Введите пароль: ")

    result = authorize(email, password)

    if "error" in result:
        print("Ошибка:", result["error"])
    else:
        print(f"Успешно. Роль: {result['role']}")