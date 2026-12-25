"""Etapa 2 - Exploração e segmentação de clientes por RFM.

Entrada:  online_retail_limpo.csv
Saída:    online_retail_rfm.csv
"""
import pandas as pd

pd.set_option('display.width', None)

df = pd.read_csv('online_retail_limpo.csv', parse_dates=['InvoiceDate'])

print('TOP 10 PRODUTOS MAIS VENDIDOS (unidades):')
print(df.groupby('Description')['Quantity'].sum().sort_values(ascending=False).head(10))

print('\nTOP 10 PAÍSES POR FATURAMENTO (£):')
print(df.groupby('Country')['TotalPrice'].sum().sort_values(ascending=False).head(10).round(2))

# Data de referência: um dia após a última compra da base
data_ref = df['InvoiceDate'].max() + pd.Timedelta(days=1)

rfm = df.groupby('Customer ID').agg(
    Recencia=('InvoiceDate', lambda x: (data_ref - x.max()).days),  # dias desde a última compra
    Frequencia=('Invoice', 'nunique'),                             # nº de compras (faturas)
    Valor=('TotalPrice', 'sum'),                                   # total gasto
).reset_index()

# Notas de 1 a 4 por quartil.
# Recência: quanto MENOR, melhor -> rótulos invertidos.
# rank(method='first') evita quartis repetidos quando muitos clientes têm o mesmo valor.
rfm['R'] = pd.qcut(rfm['Recencia'].rank(method='first'), 4, labels=[4, 3, 2, 1]).astype(int)
rfm['F'] = pd.qcut(rfm['Frequencia'].rank(method='first'), 4, labels=[1, 2, 3, 4]).astype(int)
rfm['M'] = pd.qcut(rfm['Valor'].rank(method='first'), 4, labels=[1, 2, 3, 4]).astype(int)
rfm['RFM_score'] = rfm['R'] + rfm['F'] + rfm['M']  # vai de 3 a 12


def classificar(score):
    if score >= 10:
        return 'Campeão'
    if score >= 8:
        return 'Fiel'
    if score >= 5:
        return 'Em risco'
    return 'Inativo'


rfm['Segmento'] = rfm['RFM_score'].apply(classificar)

resumo = rfm.groupby('Segmento').agg(
    Clientes=('Customer ID', 'count'),
    Recencia_media=('Recencia', 'mean'),
    Frequencia_media=('Frequencia', 'mean'),
    Faturamento=('Valor', 'sum'),
)
resumo['% clientes'] = 100 * resumo['Clientes'] / resumo['Clientes'].sum()
resumo['% faturamento'] = 100 * resumo['Faturamento'] / resumo['Faturamento'].sum()
resumo = resumo.sort_values('Faturamento', ascending=False).round(1)

print('\nRESUMO POR SEGMENTO:')
print(resumo)

rfm.to_csv('online_retail_rfm.csv', index=False)
print('\nArquivo salvo: online_retail_rfm.csv')
