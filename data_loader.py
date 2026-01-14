import pandas as pd
import requests
import psycopg2
from io import BytesIO

def load_csv(file_path):
    """Загрузка данных из CSV-файла"""
    return pd.read_csv(file_path)

def load_excel(file_path):
    """Загрузка данных из Excel-файла"""
    return pd.read_excel(file_path)

def load_sql(query, db_params):
    """Загрузка данных из PostgreSQL по SQL-запросу"""
    conn = psycopg2.connect(**db_params)
    df = pd.read_sql(query, conn)
    conn.close()
    return df

def load_api(url, params=None, headers=None):
    """Загрузка данных из внешнего API (ожидается JSON)"""
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    data = response.json()
    return pd.DataFrame(data)

# Пример использования:
if __name__ == "__main__":
    # df_csv = load_csv("data.csv")
    # df_excel = load_excel("data.xlsx")
    # db_params = {"host": "localhost", "port": 5432, "user": "user", "password": "pass", "dbname": "db"}
    # df_sql = load_sql("SELECT * FROM table", db_params)
    # df_api = load_api("https://api.example.com/data")
    pass
