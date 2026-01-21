import pandas as pd
from data_cleaning import fill_missing, drop_duplicates, encode_onehot, encode_label, scale_features, convert_dates
from data_validation import validate_missing, validate_types, detect_outliers_iqr, detect_outliers_zscore
from data_analysis import basic_statistics, train_regression, train_classification
from reporting import export_to_pdf
import numpy as np

# Генерация большого датафрейма
N = 100000
np.random.seed(42)
df = pd.DataFrame({
    'A': np.random.choice([1, 2, 3, None], size=N),
    'B': np.random.choice(['x', 'y', 'z'], size=N),
    'C': np.random.normal(50, 10, size=N),
    'D': pd.date_range('2020-01-01', periods=N, freq='T').astype(str)
})

# Очистка
cleaned_df = fill_missing(df, strategy='mean', columns=['A', 'C'])
cleaned_df = drop_duplicates(cleaned_df)
cleaned_df = encode_label(cleaned_df, 'B')
# Если нужны one-hot признаки, используйте encode_onehot для других категориальных столбцов
cleaned_df = scale_features(cleaned_df, ['C'], method='minmax')
cleaned_df = convert_dates(cleaned_df, ['D'])

# Валидация
missing = validate_missing(cleaned_df)
types = validate_types(cleaned_df)

# Анализ
stats = basic_statistics(cleaned_df)

# Сохранение отчёта
report_text = f"Статистика:\n{stats}\n\nПропуски:\n{missing}\nТипы данных:\n{types}"
export_to_pdf(report_text, [], "c:/Users/ASUS/Desktop/итоговый/final/report_big.pdf")

print("Обработка большого датафрейма завершена. Отчёт сохранён в report_big.pdf")
