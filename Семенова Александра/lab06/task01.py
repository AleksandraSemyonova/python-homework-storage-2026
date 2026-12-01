#!/usr/bin/env python3

import argparse
import re

# Регулярное выражение для поиска стандартных email-адресов
EMAIL_PATTERN = re.compile(r'[a-zA-Z0-9_]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')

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
        help="Путь к выходному файлу (необязательно). Если не указан, вывод идет в терминал."
    )
    args = parser.parse_args()
    
    with open(args.input_file, 'r', encoding='utf-8') as file:
        content = file.read()
        
    found_emails = EMAIL_PATTERN.findall(content)
    
    if args.output_file:
        with open(args.output_file, 'w', encoding='utf-8') as file:
            for email in found_emails:
                file.write(f"{email}\n")
    else:
        for email in found_emails:
            print(email)

