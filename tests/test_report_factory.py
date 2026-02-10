import sys
import os
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ReportFactory import ReportFactory
from Report import AverageGDPReport

class TestReportFactory:
    def test_get_report_success(self):
        """Тест успешного получения отчета"""
        report = ReportFactory.get_report('average-gdp')
        assert isinstance(report, AverageGDPReport)

    def test_get_report_invalid_name(self):
        """Тест получения несуществующего отчета"""
        with pytest.raises(ValueError) as exc_info:
            ReportFactory.get_report('invalid-report')
        
        assert "не найден" in str(exc_info.value)
        assert "average-gdp" in str(exc_info.value)  # список доступных отчетов