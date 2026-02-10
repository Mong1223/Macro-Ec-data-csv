from typing import List, Dict, Any
import csv
import sys

class DataReader:
    """
    CSV reader
    """
    @staticmethod
    def read_csv_files(file_paths: List[str])->List[Dict[str,Any]]:
        """
        Read data from csv files.
        file_paths: list of names of files,
        returns list of dict.
        """
        all_data = []

        for file_path in file_paths:
            try:
                with open(file_path,mode='r',encoding='utf-8') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        all_data.append(row)
            except FileNotFoundError:
                print(f"Ошибка: файл {file_path} не найден", file=sys.stderr)
            except Exception as e:
                print(f"Ошибка при чтении файла {file_path}: {e}", file=sys.stderr)
        
        return all_data
    
