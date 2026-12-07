#!/usr/bin/env python3
import argparse

MIN_AGE = 0
MAX_AGE = 120


def read_age(text: str) -> int:
    """Проверяет возраст, переданный в командной строке.

    :param text: Значение аргумента --age
    :return: Возраст в допустимых границах
    """
    message = f"Возраст должен быть целым числом от {MIN_AGE} до {MAX_AGE}"
    try:
        age = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(message) from None
    if not MIN_AGE <= age <= MAX_AGE:
        raise argparse.ArgumentTypeError(message)
    return age


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Вывести имя и возраст.")
    parser.add_argument("name", help="имя пользователя")
    parser.add_argument("--age", type=read_age,
                        help=f"возраст от {MIN_AGE} до {MAX_AGE}")
    parser.add_argument("--greet", action="store_true", help="приветствие")
    args = parser.parse_args()

    message = f"Уважаемый(ая) {args.name}" if args.greet else args.name
    if args.age is not None:
        message += f", возраст: {args.age}"
    print(message)
