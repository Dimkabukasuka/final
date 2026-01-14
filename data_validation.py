import pandas as pd
import logging
import numpy as np

def validate_duplicates(df):
    """Проверка и подсчёт дубликатов"""
    duplicates = df.duplicated().sum()
    logging.info(f"Найдено дубликатов: {duplicates}")
    return duplicates

def validate_missing(df):
    """Проверка пропущенных значений"""
    missing = df.isnull().sum()
    logging.info(f"Пропущенные значения по столбцам:\n{missing}")
    return missing

def validate_types(df):
    """Проверка типов данных"""
    types = df.dtypes
    logging.info(f"Типы данных:\n{types}")
    return types

def detect_outliers_iqr(df, column):
    """Выявление выбросов по методу IQR"""
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    outliers = df[(df[column] < Q1 - 1.5 * IQR) | (df[column] > Q3 + 1.5 * IQR)]
    logging.info(f"Выбросы по IQR в {column}: {len(outliers)}")
    return outliers

def detect_outliers_zscore(df, column):
    """Выявление выбросов по Z-score"""
    z_scores = np.abs((df[column] - df[column].mean()) / df[column].std())
    outliers = df[z_scores > 3]
    logging.info(f"Выбросы по Z-score в {column}: {len(outliers)}")
    return outliers

def log_validation_results():
    logging.basicConfig(filename='validation.log', level=logging.INFO,
                        format='%(asctime)s %(levelname)s:%(message)s')

# Пример использования:
if __name__ == "__main__":
    log_validation_results()
    # df = pd.read_csv("data.csv")
    # validate_duplicates(df)
    # validate_missing(df)
    # validate_types(df)
    # detect_outliers_iqr(df, "column_name")
    # detect_outliers_zscore(df, "column_name")
    pass
