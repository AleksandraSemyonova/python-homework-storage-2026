#!/usr/bin/env python3
import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Копирование с заменой.")
    parser.add_argument("--input", required=True, help="исходный файл")
    parser.add_argument("--output", required=True, help="копия")
    parser.add_argument("--replace", metavar="OLD=NEW")
    parser.add_argument("--append-footer", metavar="TEXT", help="подпись")
    parser.add_argument("--overwrite", action="store_true", help="перезапись")
    args = parser.parse_args()

    try:
        # При копировании сохраняем даже байты вне кодировки UTF-8.
        with open(args.input, encoding="utf-8", newline="",
                  errors="surrogateescape") as source:
            content = source.read()
    except FileNotFoundError:
        parser.error(f"Входной файл не найден: {args.input}")
    except OSError as error:
        parser.error(f"Не удалось прочитать входной файл: {error}")

    replacements = 0
    if args.replace is not None:
        if "=" not in args.replace or args.replace.startswith("="):
            parser.error("Нужен формат OLD=NEW с непустым OLD")
        old, new = args.replace.split("=", 1)
        replacements = content.count(old)
        content = content.replace(old, new)
    if args.append_footer is not None:
        newline = "\r\n" if "\r\n" in content else "\n"
        if content and not content.endswith(("\n", "\r")):
            content += newline
        content += args.append_footer + newline

    mode = "x"
    if args.overwrite:
        mode = "w"
    try:
        with open(args.output, mode, encoding="utf-8", newline="",
                  errors="surrogateescape") as target:
            target.write(content)
    except FileExistsError:
        parser.error("Файл уже существует. Для перезаписи укажите --overwrite")
    except OSError as error:
        parser.error(f"Не удалось записать выходной файл: {error}")
    print(f"Количество замен: {replacements}")
