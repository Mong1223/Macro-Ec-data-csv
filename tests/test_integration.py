import sys
import os
import pytest
from unittest.mock import patch, MagicMock

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ReportFactory import ReportGenerator

class TestIntegration:
    def test_generate_report_success(self, capsys):
        """Интеграционный тест генерации отчета"""
        generator = ReportGenerator()
        
        # Мокаем DataReader
        mock_data = [
            {'country': 'USA', 'gdp': '100'},
            {'country': 'USA', 'gdp': '200'},
            {'country': 'China', 'gdp': '300'},
        ]
        
        with patch.object(generator.data_reader, 'read_csv_files', return_value=mock_data):
            # Не должно вызывать исключений
            generator.generate_report(['test.csv'], 'average-gdp')
            
            captured = capsys.readouterr()
            assert 'Страна' in captured.out
            assert 'Средний ВВП' in captured.out
            assert 'USA' in captured.out
            assert 'China' in captured.out

    def test_generate_report_no_data(self, capsys):
        """Тест генерации отчета без данных"""
        generator = ReportGenerator()
        
        with patch.object(generator.data_reader, 'read_csv_files', return_value=[]):
            with pytest.raises(SystemExit):
                generator.generate_report(['test.csv'], 'average-gdp')
            
            captured = capsys.readouterr()
            assert "не удалось прочитать данные" in captured.err

    def test_generate_report_invalid_report_type(self):
        """Тест генерации отчета с неверным типом"""
        generator = ReportGenerator()
        
        with pytest.raises(SystemExit):
            generator.generate_report(['test.csv'], 'invalid-report')