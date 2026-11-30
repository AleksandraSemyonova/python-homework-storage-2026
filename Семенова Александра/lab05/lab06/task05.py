#!/usr/bin/env python3

import argparse
import re
from pathlib import Path

DEFAULT_ENCODING = "utf-8"

VALID_MODES = ("digits", "phones", "domains", "urls")

PATTERN_DIGITS = r"\b\d+\b"
PATTERN_PHONE_LONG = r"\+7\d{10}"
PATTERN_PHONE_FORMATTED = r"\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}"
PATTERN_PHONE_SHORT_DASH = r"\b\d{2}-\d{2}-\d{2}\b"
PATTERN_PHONE_SHORT_PLAIN = r"\b\d{6}\b"
PATTERN_DOMAIN = r"\b[a-zA-Z0-9](?:[a-zA-Z0-9.-]*[a-zA-Z0-9])?\.[a-zA-Z]{2,}\b"
PATTERN_URL = r"https?://[^\s<>\"']+"

ERROR_FILE_NOT_FOUND = "Ошибка: входной файл '{path}' не найден."
ERROR_READING_FILE = "Ошибка при чтении файла '{path}'."
ERROR_WRITING_FILE = "Ошибка при записи в файл '{path}'."
ERROR_NO_MODES = "Ошибка: не выбран ни один режим поиска."
RESULT_TERMINAL = "Всего найдено: {total} значений."
RESULT_FILE = "Всего найдено: {total} значений. Результат записан в '{path}'."


MODE_TITLES = {
    "digits": "Числа",
    "phones": "Телефоны",
    "domains": "Домены",
    "urls": "Ссылки",
}


def parse_args(argv=None):
    """
    Разбирает аргументы командной строки.

    Args:
        argv: список аргументов (по умолчанию sys.argv[1:]).

    Returns:
        argparse.Namespace: пространство имён с полями input_file,
            modes и output.
    """
    parser = argparse.ArgumentParser(
        description="Поиск чисел, телефонов, доменов и ссылок в текстовом файле."
    )
    parser.add_argument(
        "input_file",
        help="Путь к входному файлу."
    )
    parser.add_argument(
        "modes",
        nargs="+",
        choices=VALID_MODES,
        help="Режимы поиска: digits, phones, domains, urls. "
             "Можно указать несколько через пробел."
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


def find_digits(text):
    """
    Находит все числовые последовательности в тексте.

    Args:
        text: исходный текст.

    Returns:
        dict: словарь с ключами 'items' (список чисел)
              и 'count' (количество).
    """
    items = re.findall(PATTERN_DIGITS, text)
    return {"items": items, "count": len(items)}


def find_phones(text):
    """
    Находит телефонные номера во всех поддерживаемых форматах.

    Форматы:
        - +7XXXXXXXXXX
        - +7-(XXX)-XXX-XX-XX
        - XX-XX-XX
        - XXXXXX

    Args:
        text: исходный текст.

    Returns:
        dict: словарь с ключами 'items' (список номеров)
              и 'count' (количество).
    """
    patterns = [
        PATTERN_PHONE_LONG,
        PATTERN_PHONE_FORMATTED,
        PATTERN_PHONE_SHORT_DASH,
        PATTERN_PHONE_SHORT_PLAIN,
    ]
    items = []
    for pattern in patterns:
        items.extend(re.findall(pattern, text))
    return {"items": items, "count": len(items)}


def find_domains(text):
    """
    Находит доменные имена в тексте.

    Args:
        text: исходный текст.

    Returns:
        dict: словарь с ключами 'items' (список доменов)
              и 'count' (количество).
    """
    items = re.findall(PATTERN_DOMAIN, text)
    return {"items": items, "count": len(items)}


def find_urls(text):
    """
    Находит URL-адреса, начинающиеся с http:// или https://.

    Args:
        text: исходный текст.

    Returns:
        dict: словарь с ключами 'items' (список ссылок)
              и 'count' (количество).
    """
    items = re.findall(PATTERN_URL, text)
    return {"items": items, "count": len(items)}


FINDERS = {
    "digits": find_digits,
    "phones": find_phones,
    "domains": find_domains,
    "urls": find_urls,
}


def collect_results(text, modes):
    """
    Собирает результаты поиска по всем выбранным режимам.

    Args:
        text: исходный текст.
        modes: список режимов поиска.

    Returns:
        dict: словарь вида {режим: {"items": [...], "count": N}}.
    """
    results = {}
    for mode in modes:
        results[mode] = FINDERS[mode](text)
    return results


def format_results(results):
    """
    Форматирует результаты поиска в читаемый текст с секциями.

    Args:
        results: словарь результатов от collect_results().

    Returns:
        dict: словарь с ключами 'text' (отформатированный текст)
              и 'total' (общее количество найденных значений).
    """
    sections = []
    total = 0

    for mode in results:
        data = results[mode]
        count = data["count"]
        total += count
        title = MODE_TITLES.get(mode, mode)
        sections.extend(data["items"])

    text = "\n".join(sections) + ("\n" if sections else "")
    return {"text": text, "total": total}


def write_results(content, path):
    """
    Записывает текст результатов в файл.

    Args:
        content: текст для записи.
        path: путь к выходному файлу.
    """
    Path(path).write_text(content, encoding=DEFAULT_ENCODING)


def run(input_file, modes, output=None):
    """
    Выполняет поиск паттернов во входном файле и выводит результат.

    Если выходной файл указан — результаты записываются в него,
    иначе выводятся в терминал. В конце выводится общее количество
    найденных значений.

    Args:
        input_file: путь к входному файлу.
        modes: список режимов поиска.
        output: путь к выходному файлу (необязательный).

    Raises:
        FileNotFoundError: если входной файл не существует.
    """
    text = read_file(input_file)
    results = collect_results(text, modes)
    formatted = format_results(results)
    content = formatted["text"]
    total = formatted["total"]

    if output is not None:
        write_results(content, output)
        print(RESULT_FILE.format(total=total, path=output))
    else:
        if content:
            print(content)
        print(RESULT_TERMINAL.format(total=total))


if __name__ == "__main__":
    args = parse_args()

    try:
        run(args.input_file, args.modes, args.output)
    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
        raise SystemExit(1)

