#!/usr/bin/env python3

import argparse
import re

DEFAULT_ENCODING = "utf-8"

ERROR_NO_INPUT = "Ошибка: входной файл не указан. Используйте --input."
ERROR_FILE_NOT_FOUND = "Ошибка: входной файл '{path}' не найден."
ERROR_READING_FILE = "Ошибка при чтении файла '{path}'."
ERROR_WRITING_FILE = "Ошибка при записи в файл '{path}'."
RESULT_TERMINAL = "Найдено строк: {count}"
RESULT_FILE = "Найдено строк: {count}. Результат записан в '{path}'."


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


def find_matching_lines(text, word):
    """
    Находит все строки текста, содержащие заданное слово.

    Поиск регистронезависимый, выполняется с помощью
    регулярного выражения.

    Args:
        text: исходный текст.
        word: искомое слово.

    Returns:
        tuple: кортеж из списка найденных строк и их количества.
    """
    pattern = re.compile(re.escape(word), re.IGNORECASE)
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
        description="Поиск строк, содержащих заданное слово, в текстовом файле."
    )
    parser.add_argument(
        "word",
        help="Слово для поиска (регистр не учитывается)."
    )
    parser.add_argument(
        "--input", "-i",
        help="Путь к входному файлу."
    )
    parser.add_argument(
        "--output", "-o",
        help="Путь к выходному файлу. Если не указан — "
             "результат выводится в терминал."
    )
    args = parser.parse_args()

    if args.input is None:
        print(f"Ошибка: {ERROR_NO_INPUT}")
        raise SystemExit(1)

    try:
        text = read_file(args.input)
        lines, count = find_matching_lines(text, args.word)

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

