#!/usr/bin/env python3

import argparse
import re

DEFAULT_ENCODING = "utf-8"

ERROR_FILE_NOT_FOUND = "Ошибка: входной файл '{path}' не найден."
ERROR_INVALID_PATTERN = "Ошибка: некорректное регулярное выражение '{pattern}'."
ERROR_READING_FILE = "Ошибка при чтении файла '{path}'."
ERROR_WRITING_FILE = "Ошибка при записи в файл '{path}'."
RESULT_TERMINAL = "Найдено совпадений: {count}"
RESULT_FILE = "Найдено совпадений: {count}. Результат записан в '{path}'."


def validate_pattern(pattern):
    """
    Проверяет корректность регулярного выражения.

    Args:
        pattern: строка с регулярным выражением.

    Returns:
        bool: True если выражение корректно, False если нет.
    """
    try:
        re.compile(pattern)
        return True
    except re.error:
        return False


def read_file(path):
    """
    Читает содержимое текстового файла.

    Args:
        path: путь к файлу.

    Returns:
        str: содержимое файла.

    Raises:
        FileNotFoundError: если файл не существует.
    """
    try:
        with open(path, 'r', encoding=DEFAULT_ENCODING) as file:
            return file.read()
    except FileNotFoundError:
        raise FileNotFoundError(
            ERROR_FILE_NOT_FOUND.format(path=path)
        )


def find_matches(text, pattern):
    """
    Находит все совпадения с регулярным выражением в тексте.

    Args:
        text: исходный текст.
        pattern: регулярное выражение.

    Returns:
        tuple: кортеж из списка совпадений и их количества.
    """
    matches = re.findall(pattern, text)
    return matches, len(matches)


def write_matches(matches, path):
    """
    Записывает список совпадений в файл, по одному на строку.

    Args:
        matches: список совпадений.
        path: путь к выходному файлу.
    """
    content = "\n".join(matches) + ("\n" if matches else "")
    with open(path, 'w', encoding=DEFAULT_ENCODING) as file:
        file.write(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Поиск совпадений с регулярным выражением в текстовом файле."
    )
    parser.add_argument(
        "input_file",
        help="Путь к входному файлу."
    )
    parser.add_argument(
        "pattern",
        help="Регулярное выражение для поиска."
    )
    parser.add_argument(
        "--output", "-o",
        help="Путь к выходному файлу. Если не указан — "
             "результат выводится в терминал."
    )
    args = parser.parse_args()

    if not validate_pattern(args.pattern):
        print(ERROR_INVALID_PATTERN.format(pattern=args.pattern))
        raise SystemExit(1)

    try:
        text = read_file(args.input_file)
        matches, count = find_matches(text, args.pattern)

        if args.output is not None:
            write_matches(matches, args.output)
            print(RESULT_FILE.format(count=count, path=args.output))
        else:
            for match in matches:
                print(match)
            print(RESULT_TERMINAL.format(count=count))
    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
        raise SystemExit(1)

