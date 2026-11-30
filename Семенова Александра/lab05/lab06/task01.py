#!/usr/bin/env python3

import argparse
import re


# Регулярное выражение для поиска стандартных email-адресов
EMAIL_PATTERN = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')


def read_and_extract_emails(file_path):
    """
    Читает текстовый файл и извлекает из него все email-адреса.
    
    Args:
        file_path: Путь к входному файлу.
        
    Returns:
        Список найденных email-адресов.
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()
    return EMAIL_PATTERN.findall(content)


def save_results(emails, output_path=None):
    """
    Сохраняет найденные email-адреса в файл или выводит их в терминал.
    
    Args:
        emails: Список email-адресов.
        output_path: Путь к выходному файлу.
    """
    if output_path:
        with open(output_path, 'w', encoding='utf-8') as file:
            for email in emails:
                file.write(f"{email}\n")
    else:
        for email in emails:
            print(email)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Извлечение email-адресов из текстового файла."
    )
    parser.add_argument(
        "input_file", 
        type=str, 
        help="Путь к входному текстовому файлу."
    )
    parser.add_argument(
        "output_file", 
        type=str, 
        nargs='?', 
        default=None,
        help="Путь к выходному файлу (необязательно). Если не указан, вывод идет в терминал."
    )
    args = parser.parse_args()
    
    found_emails = read_and_extract_emails(args.input_file)
    
    save_results(found_emails, args.output_file)
    
    print(f"\nВсего найдено email-адресов: {len(found_emails)}")


