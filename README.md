# Итоговый проект Data Science: Автоматизация обработки данных

## Описание
Модульный проект для автоматизации загрузки, очистки, анализа данных, построения ML-моделей, генерации отчётов и интеграции с бизнес-процессами.

## Структура
- data_loader.py — загрузка данных (CSV, Excel, SQL, API)
- data_validation.py — валидация данных
- data_cleaning.py — очистка данных
- data_analysis.py — анализ и ML-модели
- reporting.py — отчёты и визуализация
- automation.py — автоматизация и интеграция

## Установка зависимостей
```
pip install pandas requests psycopg2-binary scikit-learn statsmodels matplotlib seaborn plotly reportlab openpyxl schedule
```

## Пример запуска
```python
from data_loader import load_csv
from data_validation import validate_duplicates
from data_cleaning import fill_missing
from data_analysis import basic_statistics
from reporting import export_to_pdf

# Загрузка данных
df = load_csv('data.csv')
# Валидация
validate_duplicates(df)
# Очистка
df = fill_missing(df)
# Анализ
stats = basic_statistics(df)
# Отчёт
export_to_pdf(str(stats), [], 'report.pdf')
```

## Автоматизация
Для регулярного запуска используйте automation.py:
```python
from automation import schedule_job
schedule_job()
```

## Тестирование
Тесты для ключевых функций находятся в папке tests.


