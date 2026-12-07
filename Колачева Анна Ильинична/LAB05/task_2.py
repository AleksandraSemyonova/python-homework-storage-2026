#!/usr/bin/env python3


import argparse


def calculate(x, y, operation):
    """
    Выполняет арифметическую операцию над двумя числами
    :param x: Первое число
    :param y: Второе число
    :param operation: Строка с названием операции ('add', 'sub', 'mul', 'div')
    :return: Результат вычисления
    :raises ValueError: Если операция неизвестна
    :raises ZeroDivisionError: При делении на ноль
    """
    match operation:
        case 'add':
            return x + y
        case 'sub':
            return x - y
        case 'mul':
            return x * y
        case 'div':
            if y == 0:
                raise ZeroDivisionError("Деление на ноль невозможно!")
            return x / y
        case _:
            raise ValueError(f"Неизвестная операция: {operation}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Калькулятор с историей операций')
    
    parser.add_argument('x', type=float, help='Первое число')
    parser.add_argument('y', type=float, help='Второе число')
    parser.add_argument(
        '--arithmetic', 
        choices=('add', 'sub', 'mul', 'div'), 
        help='Арифметическая операция')
    
    parser.add_argument(
        '--accuracy', 
        type=int, 
        default=1, 
        help='Количество знаков после запятой')
    
    parser.add_argument(
        '--history', 
        type=str, 
        help='Файл для сохранения истории результатов')

    args = parser.parse_args()

    if args.arithmetic is None:
        print(f'Число x={args.x}, число y={args.y}')
    else:
        try:
            result = calculate(args.x, args.y, args.arithmetic)
            
            formatted_result = f"{result:.{args.accuracy}f}"

            output_line = f"Результат {args.arithmetic}: {formatted_result}"
            
            print(output_line)
            
            if args.history:
                with open(args.history, 'a') as f:
                    f.write(output_line + '\n')
                    
        except ZeroDivisionError as e:
            parser.error(str(e))
        except ValueError as e:
            parser.error(str(e))
