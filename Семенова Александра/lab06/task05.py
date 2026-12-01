#!/usr/bin/env python3

import argparse
import re

DEFAULT_ENCODING = "utf-8"

VALID_MODES = ("digits", "phones", "domains", "urls")

PATTERN_DIGITS = r"\b\d+\b"
PATTERN_PHONE_LONG = r"\+7\d{10}"
PATTERN_PHONE_FORMATTED = r"\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}"
PATTERN_PHONE_SHORT_DASH = r"\b\d{2}-\d{2}-\d{2}\b"
PATTERN_PHONE_SHORT_PLAIN = r"\b\d{6}\b"
PATTERN_DOMAIN = r"\b[a-zA-Z0-9](?:[a-zA-Z0-9.-]*[a-zA-Z0-9])?\.[a-zA-Z]{2,}\b"
PATTERN_URL = r'https?://[^\s<>"\']+'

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


def find_digits(text):
    """
    Находит все числовые последовательности в тексте.

    Args:
        text: исходный текст.

    Returns:
        tuple: кортеж из списка чисел и их количества.
    """
    items = re.findall(PATTERN_DIGITS, text)
    return items, len(items)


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
        tuple: кортеж из списка номеров и их количества.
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
    return items, len(items)


def find_domains(text):
    """
    Находит доменные имена в тексте.

    Args:
        text: исходный текст.

    Returns:
        tuple: кортеж из списка доменов и их количества.
    """
    items = re.findall(PATTERN_DOMAIN, text)
    return items, len(items)


def find_urls(text):
    """
    Находит URL-адреса, начинающиеся с http:// или https://.

    Args:
        text: исходный текст.

    Returns:
        tuple: кортеж из списка ссылок и их количества.
    """
    items = re.findall(PATTERN_URL, text)
    return items, len(items)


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
        dict: словарь вида {режим: (items, count)}.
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
        tuple: кортеж из отформатированного текста и общего количества.
    """
    sections = []
    total = 0

    for mode in results:
        items, count = results[mode]
        total += count
        sections.extend(items)

    text = "\n".join(sections) + ("\n" if sections else "")
    return text, total


def write_results(content, path):
    """
    Записывает текст результатов в файл.

    Args:
        content: текст для записи.
        path: путь к выходному файлу.
    """
    with open(path, 'w', encoding=DEFAULT_ENCODING) as file:
        file.write(content)


if __name__ == "__main__":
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
        help="Путь к выходному файлу. Если не указан — "
             "результат выводится в терминал."
    )
    args = parser.parse_args()

    try:
        text = read_file(args.input_file)
        results = collect_results(text, args.modes)
        content, total = format_results(results)

        if args.output is not None:
            write_results(content, args.output)
            print(RESULT_FILE.format(total=total, path=args.output))
        else:
            if content:
                print(content)
            print(RESULT_TERMINAL.format(total=total))
    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
        raise SystemExit(1)

