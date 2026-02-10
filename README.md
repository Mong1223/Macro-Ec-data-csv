# Macro-Ec-data-csv

# Анализатор макроэкономических данных

Проект для анализа макроэкономических данных из CSV файлов. Создает различные отчеты на основе предоставленных данных.
На данный момент реализован только один тип.

## Быстрый старт

### Предварительные требования
- Python 3.8 или выше
- pip (менеджер пакетов Python)

### Установка

1. Клонируйте репозиторий:
```bash
git clone git@github.com:Mong1223/Macro-Ec-data-csv.git
cd Macro-Ec-data-csv
```
2. Установка зависимостей
```bash
pip install -r requirements.txt
```

3. Запуск
```bash
# Базовый запуск
python main.py --files ./files/economic1.csv ./files/economic2.csv --report average-gdp

# Или через Makefile (рекомендуется для Windows)
make
```

4. Результат

    ![img](result\result.png)
    
    Вывод отчета

5. Тесты
```bash
make test
```
 ![img](result\test.png)
    
    Результат тестов
