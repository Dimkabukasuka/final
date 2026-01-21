from data_loader import load_csv
from data_validation import validate_duplicates, validate_missing, validate_types
from data_cleaning import fill_missing, drop_duplicates
from data_analysis import basic_statistics
from reporting import export_to_pdf

# 1. Загрузка данных
csv_path = "c:/Users/ASUS/Desktop/итоговый/final/sample_data.csv"
df = load_csv(csv_path)

# 2. Валидация
duplicates = validate_duplicates(df)
missing = validate_missing(df)
types = validate_types(df)

# 3. Очистка
cleaned_df = fill_missing(df)
cleaned_df = drop_duplicates(cleaned_df)

# 4. Анализ
stats = basic_statistics(cleaned_df)

# 5. Формирование отчёта
report_text = f"Статистика:\n{stats}\n\nДубликаты: {duplicates}\nПропуски:\n{missing}\nТипы данных:\n{types}"
export_to_pdf(report_text, [], "c:/Users/ASUS/Desktop/итоговый/final/report.pdf")

print("Обработка завершена. Отчёт сохранён в report.pdf")
