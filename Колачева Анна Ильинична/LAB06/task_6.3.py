#!/usr/bin/env python3


import argparse
import re

DATE_PATTERN = r'^\d{4}-\d{2}-\d{2}$'


def validate_date(date_str):
    """
    Проверяет, соответствует ли строка формату YYYY-MM-DD
    :param date_str: Строка с датой для проверки
    :raises SystemExit: Если формат даты неверный
    """
    if not re.match(DATE_PATTERN, date_str):
        print('Ошибка! Дата должна быть указана в формате: YYYY-MM-DD')
        exit(1)


def find_lines_by_date(file_path, date_str):
    """
    Читает файл и возвращает строки, содержащие указанную дату
    :param file_path: Путь к входному файлу
    :param date_str: Нужная дата в формате YYYY-MM-DD
    :return: Список найденных строк
    :raises SystemExit: Если файл не найден
    """
    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f'Ошибка! Файл {file_path} не найден')
        exit(1)

    return [line.rstrip('\n') for line in lines if date_str in line]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск строк в лог-файле по дате')

    parser.add_argument('date', help='Дата для поиска (YYYY-MM-DD)')
    parser.add_argument('input_file', help='Путь к входному лог-файлу')
    parser.add_argument('--output_file', default=None, help='Путь к выходному файлу')

    args = parser.parse_args()

    validate_date(args.date)

    matched_lines = find_lines_by_date(args.input_file, args.date)

    if args.output_file:
        with open(args.output_file, 'w') as f:
            for line in matched_lines:
                f.write(line + '\n')
    else:
        for line in matched_lines:
            print(line)

    print(f'Количество найденных строк: {len(matched_lines)}')
