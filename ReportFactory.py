from Report import *
from DataReader import *
from tabulate import tabulate

class ReportFactory:
    "Создание отчетов"
    _reports = {
        'average-gdp': AverageGDPReport(),
    }

    @classmethod
    def get_report(cls, report_name:str)->Report:

        """Возвращает экземпляр класса"""
        if report_name not in cls._reports:
            available_reports = ', '.join(cls._reports.keys())
            raise ValueError(
                f"Отчет '{report_name}' не найден. "
                f"Доступные отчеты: {available_reports}"
            )
        report_class = cls._reports[report_name]
        return report_class
    
class ReportGenerator:
    """Класс генерации отчетов"""
    def __init__(self):
        self.data_reader = DataReader()

    def generate_report(self,file_paths:List[str],report_name:str)->None:
        """Генерирует и выводит отчет"""
        try:
            report = ReportFactory.get_report(report_name)
            data = self.data_reader.read_csv_files(file_paths)

            if not data:
                print("Ошибка: не удалось прочитать данные из файлов", file=sys.stderr)
                sys.exit(1)
            
            report_data = report.generate(data)
            
            self._display_report(report_data,report_name)
        except ValueError as e:
            print(f"Ошибка: {e}", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"Неожиданная ошибка: {e}", file=sys.stderr)
            sys.exit(1)

    def _display_report(self, report_data:List[tuple],report_name:str)->None:
        """Вывод отчета"""
        if report_name == 'average-gdp':
            headers = ['Страна', 'Средний ВВП']
        else:
            headers = ['1','2']

        print(tabulate(report_data,headers=headers,floatfmt=".2f",tablefmt="grid"))

        