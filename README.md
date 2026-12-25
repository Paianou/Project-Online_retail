# Online Retail II: limpeza, análise e segmentação RFM

Análise das vendas de um e-commerce britânico de presentes (base pública **Online Retail II**, UCI) entre **dez/2009 e dez/2011**, com limpeza dos dados em Python, exploração de vendas, segmentação de clientes por **RFM** e carga do resultado em **MySQL**.

## Principais resultados

- **29,4% dos clientes (segmento Campeão) geram 80,6% do faturamento.** São 1.730 clientes que compraram em média há 37 dias e fizeram cerca de 15 pedidos cada.
- O **Reino Unido** concentra **82,8%** do faturamento; Irlanda, Holanda e Alemanha vêm em seguida.
- **19,5% da base está Inativa** (sem compra há 473 dias em média) e responde por só 1,5% da receita.

| Segmento | Clientes | % clientes | Recência média (dias) | Pedidos médios | % faturamento |
|---|---:|---:|---:|---:|---:|
| Campeão | 1.730 | 29,4% | 37 | 15,3 | 80,6% |
| Fiel | 1.185 | 20,2% | 116 | 4,4 | 10,9% |
| Em risco | 1.817 | 30,9% | 242 | 2,2 | 7,1% |
| Inativo | 1.146 | 19,5% | 473 | 1,1 | 1,5% |

## Dados e limpeza

| Etapa | Linhas |
|---|---:|
| Base original | 1.067.371 |
| Sem descrição ou sem cliente removidos | 824.364 |
| Duplicados removidos (26.479) | |
| Devoluções (faturas "C") e quantidade/preço ≤ 0 removidos | **779.425** |

Base final: 5.878 clientes, 36.969 pedidos, 41 países e £ 17,37 milhões de faturamento.

## Como o RFM foi calculado

- **Recência:** dias desde a última compra (menor é melhor).
- **Frequência:** número de pedidos distintos.
- **Valor:** total gasto.

Cada métrica recebe nota de 1 a 4 por quartil, e a soma (3 a 12) define o segmento: Campeão (10–12), Fiel (8–9), Em risco (5–7) e Inativo (3–4).

## Estrutura

| Arquivo | O que faz |
|---|---|
| `Analise_1.py` | Limpeza da base e cálculo do faturamento por linha |
| `explorate_RFM.py` | Top produtos, faturamento por país e segmentação RFM |
| `Tranferencia_Mysql.py` | Carrega a base tratada na tabela `vendas` do MySQL |

## Como rodar

```bash
pip install -r requirements.txt
python Analise_1.py        # gera online_retail_limpo.csv
python explorate_RFM.py    # gera online_retail_rfm.csv

# opcional: carga no MySQL (credenciais por variável de ambiente)
export MYSQL_PASSWORD='sua_senha'   # MYSQL_USER, MYSQL_HOST e MYSQL_DATABASE também podem ser definidos
python Tranferencia_Mysql.py
```

## Ferramentas

Python · pandas · SQLAlchemy · MySQL

---
Autor: **Thiago Paiano Souza** · [LinkedIn](https://www.linkedin.com/in/thiago-paiano-souza-a44616361/)
