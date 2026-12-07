#!/usr/bin/env python3


import argparse
import re

PATTERNS = {
    'digits': r'\d+',
    'phones': r'\+7\d{10}|\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}}',
    'domains': r'[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
    'urls': r'https?://\S+'
}


def find_data(file_path, pattern):
    """
    Читает файл построчно и возвращает список всех совпадений с паттерном
    :param file_path: Путь к входному файлу
    :param pattern: Скомпилированный объект регулярного выражения
    :return: Список найденных совпадений
    :raises SystemExit: Если файл не найден
    """
    matches = []
    
    try:
        with open(file_path, 'r') as f:
            for line in f:
                found = pattern.findall(line)
                if found:
                    matches.extend(found)
    except FileNotFoundError:
        print(f'Ошибка! Файл {file_path} не найден')
        exit(1)
    
    return matches


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск данных в файле по заданному режиму')

    parser.add_argument('input_file', help='Путь к входному файлу')

    parser.add_argument(
        'target', 
        choices=('digits', 'phones', 'domains', 'urls') 
        help='Режим поиска')
    
    parser.add_argument('--output_file', default=None, help='Файл для сохранения результатов')

    args = parser.parse_args()

    compiled_pattern = re.compile(PATTERNS[args.target])

    results = find_data(args.input_file, compiled_pattern)

    if args.output_file:
        with open(args.output_file, 'w') as f:
            f.writelines(match + '\n' for match in results)
    else:
        for match in results:
            print(match)

    print(f'Количество найденных совпадений ({args.target}): {len(results)}')
