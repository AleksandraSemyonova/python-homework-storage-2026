#!/usr/bin/env python3


import argparse
import re


def find_matching_lines(file_path, search_word):
    """
    Читает файл и возвращает строки, содержащие искомое слово (без учёта регистра)
    :param file_path: Путь к входному файлу
    :param search_word: Слово для поиска
    :return: Список найденных строк
    :raises SystemExit: Если файл не найден
    """
    try:
        with open(file_path, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f'Ошибка: файл "{file_path}" не найден!')
        exit(2)

    pattern = re.compile(rf'\b{re.escape(search_word)}\b', re.IGNORECASE)      # Экранируем спецсимволы в слове и добавляем границы

    return [line for line in lines if pattern.search(line)]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск строк по слову в файле')

    parser.add_argument('word', help='Слово для поиска')
    parser.add_argument('-i', '--input', required=True, help='Путь к входному файлу')
    parser.add_argument('-o', '--output', default=None, help='Файл для сохранения результатов')

    args = parser.parse_args()

    matched_lines = find_matching_lines(args.input, args.word)

    if args.output:
        with open(args.output, 'w') as f:
            f.writelines(matched_lines)
        print(f'Найдено {len(matched_lines)} строк. Сохранено в "{args.output}"')
    else:
        print(f'Найдено {len(matched_lines)} строк:')
        for line in matched_lines:
            print(line, end='')
