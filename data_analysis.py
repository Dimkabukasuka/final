import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, mean_squared_error
from statsmodels.tsa.seasonal import seasonal_decompose

def basic_statistics(df):
    """Базовые статистики по числовым столбцам"""
    stats = df.describe().T
    stats['mode'] = df.mode().iloc[0]
    return stats

def time_series_analysis(df, column, freq='D'):
    """Анализ трендов и сезонности"""
    result = seasonal_decompose(df[column].dropna(), model='additive', period=7)
    return result

def detect_anomalies(df, column, method='iqr'):
    """Выявление аномалий (выбросов)"""
    if method == 'iqr':
        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)
        IQR = Q3 - Q1
        return df[(df[column] < Q1 - 1.5 * IQR) | (df[column] > Q3 + 1.5 * IQR)]
    elif method == 'zscore':
        z_scores = np.abs((df[column] - df[column].mean()) / df[column].std())
        return df[z_scores > 3]
    else:
        return pd.DataFrame()

def train_regression(X, y):
    """Построение и обучение модели линейной регрессии"""
    model = LinearRegression()
    model.fit(X, y)
    preds = model.predict(X)
    rmse = mean_squared_error(y, preds) ** 0.5
    return model, rmse

def train_classification(X, y):
    """Построение и обучение модели логистической регрессии"""
    model = LogisticRegression(max_iter=1000)
    model.fit(X, y)
    preds = model.predict(X)
    metrics = {
        'accuracy': accuracy_score(y, preds),
        'precision': precision_score(y, preds, average='weighted', zero_division=0),
        'recall': recall_score(y, preds, average='weighted', zero_division=0),
        'f1': f1_score(y, preds, average='weighted', zero_division=0),
        'roc_auc': None
    }
    # Для бинарной классификации можно добавить roc_auc
    if len(set(y)) == 2:
        try:
            metrics['roc_auc'] = roc_auc_score(y, model.predict_proba(X)[:, 1])
        except Exception:
            metrics['roc_auc'] = None
    return model, metrics

# Пример использования:
if __name__ == "__main__":
    # df = pd.read_csv("data.csv")
    # print(basic_statistics(df))
    # result = time_series_analysis(df, "value_col")
    # anomalies = detect_anomalies(df, "num_col")
    # model, rmse = train_regression(df[["feature1", "feature2"]], df["target"])
    # model, metrics = train_classification(df[["feature1", "feature2"]], df["target"])
    pass
