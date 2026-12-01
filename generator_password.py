import random
import string
def generate_password(length: int = 12) -> str:
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    password = "".join(random.choice(characters) for _ in range(length))
    return password
def main() -> None:
    print(" Генератор надёжных паролей")
    try:
        length = int(input("Введи длину пароля: "))
        if length < 4:
            print("Слишком короткий пароль. Минимум 4 символа.")
            return
        password = generate_password(length)
        print(f"\nТвой пароль: {password}")
    except ValueError:
        print("Ошибка: нужно ввести число.")
if __name__ == "__main__":
    main()