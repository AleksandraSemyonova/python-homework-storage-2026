#!/usr/bin/env python3


import argparse


MIN_AGE = 0
MAX_AGE = 120


def validate_age(value):
    """
    Проверяет, что возраст является целым числом в диапазоне от MIN_AGE до MAX_AGE
    :param value: Строка, введенная пользователем
    :return: Целое число (возраст)
    :raises argparse.ArgumentTypeError: Если число не целое или вне диапазона
    """
    try:
        age = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"Ожидалось целое число, получено: '{value}'")
    
    if not (MIN_AGE <= age <= MAX_AGE):
        raise argparse.ArgumentTypeError(f"Возраст должен быть от {MIN_AGE} до {MAX_AGE}, получено: {age}")
    
    return age


def create_greeting(name, age=None, is_formal=False):
    """
    Формирует строку приветствия
    :param name: Имя пользователя
    :param age: Возраст пользователя (может быть не передан)
    :param is_formal: Флаг, использовать ли формальное приветствие
    :return: Строка приветствия
    """
    priv = "Уважаемый(ая)" if is_formal else "Привет"
    
    if age is not None:
        return f"{priv} {name}! Вам {age} лет"
    
    return f"{priv} {name}!"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Скрипт для приветствия пользователя с опциональным возрастом")
    
    parser.add_argument(
        "name",
        help="Имя пользователя (обязательный аргумент)")
    
    parser.add_argument(
        "--age",
        type=validate_age,
        help="Возраст пользователя (целое число от 0 до 120)")
    
    parser.add_argument(
        "--greeting",
        action="store_true",
        help="Использовать вежливое приветствие ('Уважаемый(ая)')")
    
    args = parser.parse_args()

    greeting = create_greeting(args.name, args.age, args.greeting)
    print(greeting)
