import argparse
def parse_arguments():
    """Парсер аргументов"""
    parser = argparse.ArgumentParser(
        description='Анализ Макроэкономических данных',
    )
    parser.add_argument(
        '--files',
        nargs='+',
        required=True,
        help='Пути к CSV файлам'
    )
    parser.add_argument(
        '--report',
        required=True,
        help='Тип отчета'
    )

    return parser.parse_args()

