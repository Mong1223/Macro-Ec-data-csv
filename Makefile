.PHONY: test test-cov clean install
file_paths = .\files\economic1.csv .\files\economic2.csv
report = average-gdp

all: main

main:
	python main.py --files $(file_paths) --report $(report)

install:
	pip install -r requirements.txt

test:
	python -m pytest tests/ -v

test-cov:
	python -m pytest tests/ --cov=./ --cov-report=html -v

test-fast:
	python -m pytest tests/ -xvs

clean:
	del /Q /F *.pyc 2>nul
	del /Q /F tests\*.pyc 2>nul
	rmdir /S /Q __pycache__ 2>nul
	rmdir /S /Q tests\__pycache__ 2>nul
	rmdir /S /Q .pytest_cache 2>nul
	del /Q /F .coverage 2>nul
	rmdir /S /Q htmlcov 2>nul
