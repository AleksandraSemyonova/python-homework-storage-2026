#!/usr/bin/env python3


import argparse
import re


def find_matches(file_path, compiled_pattern):
    """
    Читает файл построчно и возвращает список всех совпадений с паттерном
    :param file_path: Путь к входному файлу
    :param compiled_pattern: Скомпилированный объект регулярного выражения
    :return: Список совпадений
    :raises SystemExit: Если файл не найден
    """
    matches = []
    try:
        with open(file_path, 'r') as f:
            for line in f: 
                found = compiled_pattern.findall(line)
                if found:
                    matches.extend(found)
    except FileNotFoundError:
        print(f'Ошибка! Файл {file_path} не найден')
        exit(1)
    
    return matches


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск совпадений с regex в файле')

    parser.add_argument('pattern', help='Регулярное выражение для поиска')
    parser.add_argument('input_file', help='Путь к входному файлу')
    parser.add_argument('--output_file', default=None, help='Файл для сохранения результатов')

    args = parser.parse_args()

 # Компиляция + проверка синтаксиса
    try:
        pattern = re.compile(args.pattern)
    except re.error:
        print(f'Ошибка! Некорректный паттерн: {args.pattern}')
        exit(1)

    matches = find_matches(args.input_file, pattern)

    if args.output_file:
        with open(args.output_file, 'w') as f:
            f.writelines(match + '\n' for match in matches)
    else:
        for match in matches:
            print(match)

    print(f'Количество найденных совпадений: {len(matches)}')
