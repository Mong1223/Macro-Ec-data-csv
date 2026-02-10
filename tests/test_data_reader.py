import sys
import os
import pytest
from unittest.mock import mock_open, patch

# Добавляем путь к проекту
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from DataReader import DataReader

class TestDataReader:
    def test_read_csv_files_success(self):
        """Тест успешного чтения CSV файлов"""
        file_paths = ['tests/test_data/sample.csv']
        data = DataReader.read_csv_files(file_paths)
        
        assert len(data) == 9  # 9 строк в sample.csv
        assert isinstance(data, list)
        assert all(isinstance(row, dict) for row in data)
        assert data[0]['country'] == 'United States'
        assert data[0]['gdp'] == '25462'

    def test_read_csv_files_multiple(self):
        """Тест чтения нескольких файлов"""
        file_paths = [
            'tests/test_data/sample.csv',
            'tests/test_data/sample.csv'  # читаем дважды
        ]
        data = DataReader.read_csv_files(file_paths)
        
        assert len(data) == 18  # 9 строк × 2 файла

    def test_read_csv_files_not_found(self, capsys):
        """Тест обработки отсутствующего файла"""
        file_paths = ['tests/test_data/nonexistent.csv']
        data = DataReader.read_csv_files(file_paths)
        
        captured = capsys.readouterr()
        assert "не найден" in captured.err
        assert data == []  # должен вернуть пустой список

    def test_read_csv_files_empty(self):
        """Тест чтения пустого файла"""
        file_paths = ['tests/test_data/empty.csv']
        data = DataReader.read_csv_files(file_paths)
        
        # DictReader вернет пустой список для файла только с заголовками
        assert data == []

    def test_read_csv_files_invalid_data(self):
        """Тест чтения файла с невалидными данными"""
        file_paths = ['tests/test_data/invalid.csv']
        data = DataReader.read_csv_files(file_paths)
        
        # Должен прочитать строки, даже с невалидными данными
        assert len(data) == 2
        assert data[0]['gdp'] == 'invalid'

    @patch('builtins.open', side_effect=PermissionError("Access denied"))
    def test_read_csv_files_permission_error(self, mock_file, capsys):
        """Тест обработки ошибки доступа к файлу"""
        file_paths = ['tests/test_data/sample.csv']
        data = DataReader.read_csv_files(file_paths)
        
        captured = capsys.readouterr()
        assert "Ошибка при чтении файла" in captured.err
        assert data == []