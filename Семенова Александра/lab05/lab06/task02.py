#!/usr/bin/env python3

import argparse
import re
from pathlib import Path

DEFAULT_ENCODING = "utf-8"

ERROR_NO_INPUT = "Ошибка: входной файл не указан. Используйте --input."
ERROR_FILE_NOT_FOUND = "Ошибка: входной файл '{path}' не найден."
ERROR_READING_FILE = "Ошибка при чтении файла '{path}'."
ERROR_WRITING_FILE = "Ошибка при записи в файл '{path}'."
RESULT_TERMINAL = "Найдено строк: {count}"
RESULT_FILE = "Найдено строк: {count}. Результат записан в '{path}'."


def parse_args(argv=None):
    """
    Разбирает аргументы командной строки.

    Args:
        argv: список аргументов.

    Returns:
        argparse.Namespace: пространство имён с полями input, output, word.
    """
    parser = argparse.ArgumentParser(
        description="Поиск строк, содержащих заданное слово, в текстовом файле."
    )
    parser.add_argument(
        "word",
        help="Слово для поиска (регистр не учитывается)."
    )
    parser.add_argument(
        "--input", "-i",
        default=None,
        help="Путь к входному файлу."
    )
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Путь к выходному файлу. Если не указан — "
             "результат выводится в терминал."
    )
    return parser.parse_args(argv)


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


def find_matching_lines(text, word):
    """
    Находит все строки текста, содержащие заданное слово.

    Поиск регистронезависимый, выполняется с помощью
    регулярного выражения.

    Args:
        text: исходный текст.
        word: искомое слово.

    Returns:
        dict: словарь с ключами 'lines' (список найденных строк)
              и 'count' (количество найденных строк).
    """
    pattern = re.compile(re.escape(word), re.IGNORECASE)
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


def run(input_file, word, output=None):
    """
    Выполняет поиск строк по слову во входном файле и выводит результат.

    Если выходной файл указан — найденные строки записываются в него,
    иначе выводятся в терминал. Количество найденных строк выводится
    всегда.

    Args:
        input_file: путь к входному файлу.
        word: искомое слово.
        output: путь к выходному файлу (необязательный).

    Raises:
        ValueError: если входной файл не указан.
        FileNotFoundError: если входной файл не существует.
    """
    if input_file is None:
        raise ValueError(ERROR_NO_INPUT)

    text = read_file(input_file)
    result = find_matching_lines(text, word)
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
        run(args.input, args.word, args.output)
    except (ValueError, FileNotFoundError) as e:
        print(f"Ошибка: {e}")
        raise SystemExit(1)

