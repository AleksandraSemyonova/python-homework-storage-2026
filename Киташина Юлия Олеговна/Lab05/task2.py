#!/usr/bin/env python3
import argparse


def calculate(x: float, y: float, operation: str) -> float:
    """Выполняет выбранную арифметическую операцию.

    :param x: Левый операнд
    :param y: Правый операнд
    :param operation: Операция add, sub, mul или div
    :return: Результат вычисления
    """
    match operation:
        case "add":
            return x + y
        case "sub":
            return x - y
        case "mul":
            return x * y
        case "div":
            if y == 0:
                raise ValueError("Делить на ноль нельзя")
            return x / y
        case _:
            raise ValueError("Неизвестная операция")


def append_result(path: str, result: str) -> None:
    """Добавляет одну строку в историю вычислений.

    :param path: Путь к файлу истории
    :param result: Результат с заданной точностью
    :return: Ничего не возвращает (None)
    """
    with open(path, "a+", encoding="utf-8") as history:
        history.seek(0)
        previous = history.read()
        if previous and not previous.endswith("\n"):
            history.write("\n")
        print(result, file=history)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Вычисления с двумя числами.")
    parser.add_argument("x", type=float, help="первое число")
    parser.add_argument("y", type=float, help="второе число")
    parser.add_argument("--operation", choices=("add", "sub", "mul", "div"))
    parser.add_argument("--precision", type=int, help="знаки после запятой")
    parser.add_argument("--output", help="файл истории")
    args = parser.parse_args()

    if args.precision is not None and args.precision < 0:
        parser.error("Точность должна быть неотрицательной")
    if args.operation is None:
        print(args.x, args.y)
    else:
        try:
            result = calculate(args.x, args.y, args.operation)
        except ValueError as error:
            parser.error(str(error))
        line = str(result)
        if args.precision is not None:
            line = f"{result:.{args.precision}f}"
        if args.output is not None:
            try:
                append_result(args.output, line)
            except (OSError, UnicodeError) as error:
                parser.error(f"Не удалось записать историю: {error}")
        print(line)
