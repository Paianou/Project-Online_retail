import os

import pandas as pd
from sqlalchemy import create_engine

# Credenciais lidas de variáveis de ambiente (nunca escreva a senha no código).
# Exemplo (Linux/macOS):  export MYSQL_PASSWORD='sua_senha'
# Exemplo (Windows):      setx MYSQL_PASSWORD "sua_senha"
usuario = os.getenv('MYSQL_USER', 'root')
senha = os.environ['MYSQL_PASSWORD']
host = os.getenv('MYSQL_HOST', 'localhost')
banco = os.getenv('MYSQL_DATABASE', 'ecommerce')

df = pd.read_csv('online_retail_limpo.csv')

engine = create_engine(f'mysql+pymysql://{usuario}:{senha}@{host}/{banco}')

df.to_sql('vendas', con=engine, if_exists='replace', index=False)

print("Dados importados com sucesso!")
