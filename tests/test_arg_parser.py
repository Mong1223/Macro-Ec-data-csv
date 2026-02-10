import sys
import os
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ArgParser import parse_arguments

class TestArgParser:
    def test_parse_arguments_success(self):
        """Тест успешного парсинга аргументов"""
        test_args = [
            '--files', 'file1.csv', 'file2.csv',
            '--report', 'average-gdp'
        ]
        
        # Мокаем sys.argv
        import sys as sys_module
        original_argv = sys_module.argv
        sys_module.argv = ['test.py'] + test_args
        
        try:
            args = parse_arguments()
            assert args.files == ['file1.csv', 'file2.csv']
            assert args.report == 'average-gdp'
        finally:
            sys_module.argv = original_argv

    def test_parse_arguments_missing_files(self):
        """Тест отсутствия обязательного аргумента --files"""
        test_args = ['--report', 'average-gdp']
        
        import sys as sys_module
        original_argv = sys_module.argv
        sys_module.argv = ['test.py'] + test_args
        
        try:
            with pytest.raises(SystemExit):
                parse_arguments()
        finally:
            sys_module.argv = original_argv

    def test_parse_arguments_missing_report(self):
        """Тест отсутствия обязательного аргумента --report"""
        test_args = ['--files', 'file1.csv']
        
        import sys as sys_module
        original_argv = sys_module.argv
        sys_module.argv = ['test.py'] + test_args
        
        try:
            with pytest.raises(SystemExit):
                parse_arguments()
        finally:
            sys_module.argv = original_argv