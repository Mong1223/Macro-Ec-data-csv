import sys
import os
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Report import AverageGDPReport

class TestAverageGDPReport:
    def test_generate_success(self):
        """Тест успешной генерации отчета"""
        report = AverageGDPReport()
        
        test_data = [
            {'country': 'USA', 'gdp': '100'},
            {'country': 'USA', 'gdp': '200'},
            {'country': 'China', 'gdp': '150'},
            {'country': 'China', 'gdp': '250'},
        ]
        
        result = report.generate(test_data)
        
        # Проверяем структуру результата
        assert isinstance(result, list)
        assert all(isinstance(item, tuple) and len(item) == 2 for item in result)
        
        # Проверяем вычисления
        usa_avg = next(v for c, v in result if c == 'USA')
        china_avg = next(v for c, v in result if c == 'China')
        
        assert usa_avg == 150.0  # (100 + 200) / 2
        assert china_avg == 200.0  # (150 + 250) / 2
        
        # Проверяем сортировку (по убыванию)
        assert result[0][0] == 'China'  # 200 > 150

    def test_generate_with_invalid_gdp(self):
        """Тест генерации с невалидными значениями GDP"""
        report = AverageGDPReport()
        
        test_data = [
            {'country': 'USA', 'gdp': '100'},
            {'country': 'USA', 'gdp': 'invalid'},  # Пропустится
            {'country': 'USA', 'gdp': '200'},
        ]
        
        result = report.generate(test_data)
        usa_avg = next(v for c, v in result if c == 'USA')
        assert usa_avg == 150.0  # (100 + 200) / 2

    def test_generate_empty_data(self):
        """Тест генерации с пустыми данными"""
        report = AverageGDPReport()
        result = report.generate([])
        assert result == []

    def test_generate_missing_gdp_key(self):
        """Тест генерации при отсутствии ключа 'gdp'"""
        report = AverageGDPReport()
        
        test_data = [
            {'country': 'USA', 'other': '100'},
            {'country': 'USA', 'gdp': '200'},
        ]
        
        result = report.generate(test_data)
        usa_avg = next(v for c, v in result if c == 'USA')
        assert usa_avg == 200.0  # только вторая запись учтется

    def test_get_name(self):
        """Тест получения имени отчета"""
        report = AverageGDPReport()
        assert report.get_name() == 'average-gdp'