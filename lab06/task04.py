#!/usr/bin/env python3

import argparse
import re
from pathlib import Path


DEFAULT_ENCODING = "utf-8"

ERROR_FILE_NOT_FOUND = "Ошибка: входной файл '{path}' не найден."
ERROR_INVALID_PATTERN = "Ошибка: некорректное регулярное выражение '{pattern}'."
ERROR_READING_FILE = "Ошибка при чтении файла '{path}'."
ERROR_WRITING_FILE = "Ошибка при записи в файл '{path}'."
RESULT_TERMINAL = "Найдено совпадений: {count}"
RESULT_FILE = "Найдено совпадений: {count}. Результат записан в '{path}'."


def parse_args(argv=None):
    """
    Разбирает аргументы командной строки.

    Args:
        argv: список аргументов (по умолчанию sys.argv[1:]).

    Returns:
        argparse.Namespace: пространство имён с полями input_file,
            pattern и output.
    """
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
        default=None,
        help="Путь к выходному файлу. Если не указан — "
             "результат выводится в терминал."
    )
    return parser.parse_args(argv)


def validate_pattern(pattern):
    """
    Проверяет корректность регулярного выражения.

    Args:
        pattern: строка с регулярным выражением.

    Returns:
        dict: словарь с ключом 'valid' (bool).

    Raises:
        re.error: если регулярное выражение некорректно.
    """
    re.compile(pattern)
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


def find_matches(text, pattern):
    """
    Находит все совпадения с регулярным выражением в тексте.

    Args:
        text: исходный текст.
        pattern: регулярное выражение.

    Returns:
        dict: словарь с ключами 'matches' (список совпадений)
              и 'count' (количество совпадений).
    """
    matches = re.findall(pattern, text)
    return {"matches": matches, "count": len(matches)}


def write_matches(matches, path):
    """
    Записывает список совпадений в файл, по одному на строку.

    Args:
        matches: список совпадений.
        path: путь к выходному файлу.
    """
    content = "\n".join(matches) + ("\n" if matches else "")
    Path(path).write_text(content, encoding=DEFAULT_ENCODING)


def run(input_file, pattern, output=None):
    """
    Выполняет поиск совпадений по регулярному выражению во входном файле
    и выводит результат.

    Если выходной файл указан - найденные совпадения записываются в него,
    иначе выводятся в терминал. Количество найденных совпадений выводится
    всегда.

    Args:
        input_file: путь к входному файлу.
        pattern: регулярное выражение.
        output: путь к выходному файлу (необязательный).

    Raises:
        re.error: если регулярное выражение некорректно.
        FileNotFoundError: если входной файл не существует.
    """
    validate_pattern(pattern)

    text = read_file(input_file)
    result = find_matches(text, pattern)
    matches = result["matches"]
    count = result["count"]

    if output is not None:
        write_matches(matches, output)
        print(RESULT_FILE.format(count=count, path=output))
    else:
        for match in matches:
            print(match)
        print(RESULT_TERMINAL.format(count=count))


if __name__ == "__main__":
    args = parse_args()

    try:
        run(args.input_file, args.pattern, args.output)
    except (re.error, FileNotFoundError) as e:
        print(f"Ошибка: {e}")


