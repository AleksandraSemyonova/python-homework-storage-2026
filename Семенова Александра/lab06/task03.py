#!/usr/bin/env python3

import argparse
import re

DATE_PATTERN = r"^\d{4}-\d{2}-\d{2}$"
DEFAULT_ENCODING = "utf-8"

ERROR_FILE_NOT_FOUND = "Ошибка: входной файл '{path}' не найден."
ERROR_INVALID_DATE = (
    "Ошибка: дата '{date}' указана в неверном формате. "
    "Ожидается формат YYYY-MM-DD."
)
ERROR_READING_FILE = "Ошибка при чтении файла '{path}'."
ERROR_WRITING_FILE = "Ошибка при записи в файл '{path}'."
RESULT_TERMINAL = "Найдено строк: {count}"
RESULT_FILE = "Найдено строк: {count}. Результат записан в '{path}'."


def validate_date(date):
    """
    Проверяет, что дата соответствует формату YYYY-MM-DD.

    Args:
        date: строка с датой для проверки.

    Returns:
        bool: True если формат верный, False если нет.
    """
    return bool(re.fullmatch(DATE_PATTERN, date))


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


def find_matching_lines(text, date):
    """
    Находит все строки текста, содержащие указанную дату.

    Args:
        text: исходный текст.
        date: искомая дата в формате YYYY-MM-DD.

    Returns:
        tuple: кортеж из списка найденных строк и их количества.
    """
    pattern = re.compile(re.escape(date))
    lines = [line for line in text.splitlines() if pattern.search(line)]
    return lines, len(lines)


def write_lines(lines, path):
    """
    Записывает список строк в файл, по одной на строку.

    Args:
        lines: список строк.
        path: путь к выходному файлу.
    """
    content = "\n".join(lines) + ("\n" if lines else "")
    with open(path, 'w', encoding=DEFAULT_ENCODING) as file:
        file.write(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Поиск строк с указанной датой в лог-файле."
    )
    parser.add_argument(
        "input_file",
        help="Путь к входному лог-файлу."
    )
    parser.add_argument(
        "date",
        help="Дата для поиска в формате YYYY-MM-DD."
    )
    parser.add_argument(
        "--output", "-o",
        help="Путь к выходному файлу. Если не указан — "
             "результат выводится в терминал."
    )
    args = parser.parse_args()

    if not validate_date(args.date):
        print(ERROR_INVALID_DATE.format(date=args.date))
        raise SystemExit(1)

    try:
        text = read_file(args.input_file)
        lines, count = find_matching_lines(text, args.date)

        if args.output is not None:
            write_lines(lines, args.output)
            print(RESULT_FILE.format(count=count, path=args.output))
        else:
            for line in lines:
                print(line)
            print(RESULT_TERMINAL.format(count=count))
    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
        raise SystemExit(1)

