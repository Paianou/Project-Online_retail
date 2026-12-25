"""Etapa 1 - Limpeza da base Online Retail II.

Entrada:  online_retail_II.csv
Saída:    online_retail_limpo.csv
"""
import pandas as pd

pd.set_option('display.width', None)

df = pd.read_csv('online_retail_II.csv')
print(f'Linhas originais: {len(df):,}')
print('Colunas:', list(df.columns))

# 1. Remove linhas sem descrição ou sem cliente (não entram na análise de clientes)
df = df.dropna(subset=['Description', 'Customer ID'])
print(f'Após remover nulos: {len(df):,}')

# 2. Remove duplicados
duplicados = df.duplicated().sum()
df = df.drop_duplicates()
print(f'Duplicados removidos: {duplicados:,}')

# 3. Tipos
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['Customer ID'] = df['Customer ID'].astype(int)
df['Quantity'] = df['Quantity'].astype(int)
df['Invoice'] = df['Invoice'].astype(str)

# 4. Remove devoluções (faturas que começam com "C") e quantidades/preços inválidos
devolucoes = df['Invoice'].str.startswith('C').sum()
df = df[~df['Invoice'].str.startswith('C')]
df = df[(df['Quantity'] > 0) & (df['Price'] > 0)]
print(f'Devoluções removidas: {devolucoes:,}')
print(f'Após limpeza: {len(df):,} linhas')

# 5. Faturamento por linha
df['TotalPrice'] = df['Quantity'] * df['Price']
print(f'Faturamento total: £ {df["TotalPrice"].sum():,.2f}')

df.to_csv('online_retail_limpo.csv', index=False)
print('Arquivo salvo: online_retail_limpo.csv')
