#!/usr/bin/env python3


import argparse
SORT_ASC = 'asc'
SORT_DESC = 'desc'
SORT_NONE = 'none'

def process_strings(strings, min_len=0, unique=False, sort_way='none'):
    """
    Обрабатывает список строк согласно заданным параметрам
    :param strings: Исходный список строк
    :param min_len: Минимальная допустимая длина строки
    :param unique: Нужно ли удалить дубликаты
    :param sort_way: Порядок сортировки ('asc', 'desc', 'none')
    :return: Обработанный список строк
    """
    result = strings
    
    if min_len > 0:
        result = [s for s in result if len(s) >= min_len]
    
    if unique:
        result = list(dict.fromkeys(result))
    
    if sort_way == SORT_ASC:
        result = sorted(result)
    elif sort_way == SORT_DESC:
        result = sorted(result, reverse=True)
    
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Обработка и анализ строк')
    
    parser.add_argument(
        'strings', 
        nargs='+', 
        help='Одна или несколько строк для обработки'
    )
    parser.add_argument(
        '--count_str', 
        action='store_true', 
        help='Вывести количество строк после всех преобразований'
    )
    parser.add_argument(
        '--unique_str', 
        action='store_true', 
        help='Удалить дубликаты, сохранив порядок'
    )
    parser.add_argument(
        '--min_len', 
        type=int, 
        default=0, 
        help='Минимальная длина строки'
    )
    parser.add_argument(
        '--sort', 
        choices=(SORT_ASC, SORT_DESC, SORT_NONE),  
        help='Направление сортировки'
    )

    args = parser.parse_args()

    processed = process_strings(
        args.strings, 
        args.min_len, 
        args.unique_str, 
        args.sort)

    if args.count_str:
        print(len(processed))
    else:
        for s in processed:
            print(s)
