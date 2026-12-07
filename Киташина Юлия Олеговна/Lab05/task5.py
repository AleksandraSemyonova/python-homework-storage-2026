#!/usr/bin/env python3
import argparse
import string

MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_LENGTH = 64

_next_position = 0


def generate_password(length: int, alphabet: str) -> str:
    """Собирает учебный пароль по хешам порядковых номеров символов.

    :param length: Длина пароля
    :param alphabet: Разрешённые символы
    :return: Сгенерированный пароль
    """
    global _next_position
    password = ""
    for _ in range(length):
        index = hash(str(_next_position)) % len(alphabet)
        password += alphabet[index]
        _next_position += 1
    return password


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Учебный генератор паролей для ЛР5.")
    parser.add_argument("--length", type=int, required=True, help="длина")
    parser.add_argument("--count", type=int, default=1, help="количество")
    parser.add_argument("--no-digits", action="store_true", help="без цифр")
    parser.add_argument("--no-special", action="store_true", help="без знаков")
    parser.add_argument("--output", help="сохранить в новый файл")
    args = parser.parse_args()

    if not MIN_PASSWORD_LENGTH <= args.length <= MAX_PASSWORD_LENGTH:
        parser.error(f"Длина пароля должна быть от {MIN_PASSWORD_LENGTH} "
                     f"до {MAX_PASSWORD_LENGTH}")
    if args.count <= 0:
        parser.error("Количество паролей должно быть положительным")
    alphabet = string.ascii_letters
    if not args.no_digits:
        alphabet += string.digits
    if not args.no_special:
        alphabet += string.punctuation
    if not alphabet:
        parser.error("Для генерации не осталось разрешённых символов")

    passwords = (generate_password(args.length, alphabet)
                 for _ in range(args.count))
    if args.output is None:
        for password in passwords:
            print(password)
    else:
        try:
            with open(args.output, "x", encoding="utf-8") as target:
                for password in passwords:
                    print(password, file=target)
        except FileExistsError:
            parser.error("Файл для паролей уже существует")
        except OSError as error:
            parser.error(f"Не удалось сохранить пароли: {error}")
