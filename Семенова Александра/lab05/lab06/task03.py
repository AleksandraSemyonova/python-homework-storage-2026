#!/usr/bin/env python3

import argparse
import re
from pathlib import Path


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


def parse_args(argv=None):
    """
    Разбирает аргументы командной строки.

    Args:
        argv: список аргументов (по умолчанию sys.argv[1:]).

    Returns:
        argparse.Namespace: пространство имён с полями input_file,
            output и date.
    """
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
        default=None,
        help="Путь к выходному файлу. Если не указан — "
             "результат выводится в терминал."
    )
    return parser.parse_args(argv)


def validate_date(date):
    """
    Проверяет, что дата соответствует формату YYYY-MM-DD.

    Args:
        date: строка с датой для проверки.

    Returns:
        dict: словарь с ключом 'valid' (bool).

    Raises:
        ValueError: если формат даты неверный.
    """
    if not re.fullmatch(DATE_PATTERN, date):
        raise ValueError(ERROR_INVALID_DATE.format(date=date)) #потому что у нас есть готовый текст, в который мы подставляем значение. Поэтому format() 
    return {"valid": True}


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
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(
            ERROR_FILE_NOT_FOUND.format(path=path)
        )
    return file_path.read_text(encoding=DEFAULT_ENCODING)


def find_matching_lines(text, date):
    """
    Находит все строки текста, содержащие указанную дату.

    Args:
        text: исходный текст.
        date: искомая дата в формате YYYY-MM-DD.

    Returns:
        dict: словарь с ключами 'lines' (список найденных строк)
              и 'count' (количество найденных строк).
    """
    pattern = re.compile(re.escape(date))
    lines = [line for line in text.splitlines() if pattern.search(line)]
    return {"lines": lines, "count": len(lines)}


def write_lines(lines, path):
    """
    Записывает список строк в файл, по одной на строку.

    Args:
        lines: список строк.
        path: путь к выходному файлу.
    """
    content = "\n".join(lines) + ("\n" if lines else "")
    Path(path).write_text(content, encoding=DEFAULT_ENCODING)


def run(input_file, date, output=None):
    """
    Выполняет поиск строк по дате во входном файле и выводит результат.

    Если выходной файл указан — найденные строки записываются в него,
    иначе выводятся в терминал. Количество найденных строк выводится
    всегда.

    Args:
        input_file: путь к входному файлу.
        date: искомая дата в формате YYYY-MM-DD.
        output: путь к выходному файлу (необязательный).

    Raises:
        ValueError: если дата в неверном формате.
        FileNotFoundError: если входной файл не существует.
    """
    validate_date(date)

    text = read_file(input_file)
    result = find_matching_lines(text, date)
    lines = result["lines"]
    count = result["count"]

    if output is not None:
        write_lines(lines, output)
        print(RESULT_FILE.format(count=count, path=output))
    else:
        for line in lines:
            print(line)
        print(RESULT_TERMINAL.format(count=count))


if __name__ == "__main__":
    args = parse_args()

    try:
        run(args.input_file, args.date, args.output)
    except (ValueError, FileNotFoundError) as e:
        print(f"Ошибка: {e}")
        raise SystemExit(1)

