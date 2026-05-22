import pandas as pd
from sqlalchemy import create_engine

def save_dbscript():
    # lê csv
    df = pd.read_csv("amazon.csv")

    # conexão sql server
    # conexao deve ser relativa a nome do banco de dados/localhost
    engine = create_engine(
    "mssql+pyodbc://DESKTOP-SUG6FA1\\SQLEXPRESS01/AmazonAnalytics?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
)

    # joga no banco
    df.to_sql(
        "products_raw",
        engine,
        if_exists="replace",
        index=False
    )

    print("importado")

