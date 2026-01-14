import pandas as pd
from sklearn.preprocessing import OneHotEncoder, LabelEncoder, StandardScaler, MinMaxScaler

def fill_missing(df, strategy="mean", columns=None):
    """Обработка пропущенных значений: mean, median, drop"""
    df_copy = df.copy()
    if columns is None:
        columns = df_copy.select_dtypes(include=["float", "int"]).columns
    for col in columns:
        if strategy == "mean":
            df_copy[col] = df_copy[col].fillna(df_copy[col].mean())
        elif strategy == "median":
            df_copy[col] = df_copy[col].fillna(df_copy[col].median())
        elif strategy == "drop":
            df_copy = df_copy.dropna(subset=[col])
    return df_copy

def drop_duplicates(df):
    """Удаление дубликатов"""
    return df.drop_duplicates()

def encode_onehot(df, columns):
    """One-Hot Encoding для категориальных признаков"""
    return pd.get_dummies(df, columns=columns)

def encode_label(df, column):
    """Label Encoding для одного столбца"""
    le = LabelEncoder()
    df_copy = df.copy()
    df_copy[column] = le.fit_transform(df_copy[column])
    return df_copy

def scale_features(df, columns, method="standard"):
    """Масштабирование числовых признаков: standard, minmax"""
    df_copy = df.copy()
    if method == "standard":
        scaler = StandardScaler()
    else:
        scaler = MinMaxScaler()
    df_copy[columns] = scaler.fit_transform(df_copy[columns])
    return df_copy

def convert_dates(df, columns):
    """Преобразование строковых дат в datetime"""
    df_copy = df.copy()
    for col in columns:
        df_copy[col] = pd.to_datetime(df_copy[col], errors="coerce")
    return df_copy

# Пример использования:
if __name__ == "__main__":
    # df = pd.read_csv("data.csv")
    # df = fill_missing(df, strategy="mean")
    # df = drop_duplicates(df)
    # df = encode_onehot(df, ["category_col"])
    # df = encode_label(df, "label_col")
    # df = scale_features(df, ["num_col1", "num_col2"])
    # df = convert_dates(df, ["date_col"])
    pass
