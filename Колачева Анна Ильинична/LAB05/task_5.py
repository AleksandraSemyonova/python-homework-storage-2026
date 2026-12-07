#!/usr/bin/env python3


import argparse
import random
import string

MIN_LENGTH = 8
MAX_LENGTH = 64


def generate_password(length, symbols):
    """
    Генерирует один случайный пароль заданной длины из указанного набора символов
    :param length: Длина пароля
    :param symbols: Строка с допустимыми символами
    :return: Сгенерированный пароль
    """
    return ''.join(random.choice(symbols) for _ in range(length))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Генератор случайных паролей')

    parser.add_argument('length', type=int, help=f'Длина пароля (от {MIN_LENGTH} до {MAX_LENGTH})')
    parser.add_argument('count', type=int, help='Количество паролей для генерации')
    parser.add_argument('--no-number', action='store_true', help='Исключить цифры')
    parser.add_argument('--no-special', action='store_true', help='Исключить спецсимволы')
    parser.add_argument('--output', default=None, help='Файл для сохранения паролей')

    args = parser.parse_args()

    if not (MIN_LENGTH <= args.length <= MAX_LENGTH):
        parser.error(f'Длина пароля должна быть от {MIN_LENGTH} до {MAX_LENGTH}!')

    symbols = string.ascii_letters
    if not args.no_number:
        symbols += string.digits

    if not args.no_special:
        symbols += string.punctuation

    if not symbols:
        parser.error('Невозможно сгенерировать пароль!')

    passwords = [generate_password(args.length, symbols) for _ in range(args.count)]


    desc = ("(без цифр и спецсимволов)" if args.no_number and args.no_special else
    "(без цифр)" if args.no_number else
    "(без спецсимволов)" if args.no_special else "")

    if args.output:
        with open(args.output, 'w') as f:
            for el in passwords:
                f.write(el + '\n')
        print(f'Сгенерировано {args.count} паролей. Сохранено в "{args.output}"')
    else:
        for i, el in enumerate(passwords, 1):
            print(f"Пароль {i}{desc}: {el}")
