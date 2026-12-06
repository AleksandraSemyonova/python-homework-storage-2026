#!/usr/bin/env python3


import argparse
import re


EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'


def find_emails(file_path):
    """
    Читает файл и возвращает список найденных email-адресов
    :param file_path: Путь к входному файлу
    :return: Список найденных email-адресов
    :raises SystemExit: Если файл не найден
    """
    try:
        with open(file_path, 'r') as f:
            content = f.read()
    except FileNotFoundError:
        print(f'Ошибка: файл "{file_path}" не найден!')
        exit(2)

    return re.findall(EMAIL_PATTERN, content)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск email-адресов в файле')

    parser.add_argument('input_file', help='Входной текстовый файл')
    parser.add_argument('--output', default=None, help='Выходной файл для сохранения email')

    args = parser.parse_args()

    emails = find_emails(args.input_file)

    if args.output:
        with open(args.output, 'w') as f:
            for email in emails:
                f.write(email + '\n')
        print(f'Найдено {len(emails)} email-адресов. Сохранено в "{args.output}"')
    else:
        for email in emails:
            print(email)
        print(f'\nВсего найдено: {len(emails)} email-адресов')
