import sqlite3
import pandas as pd

conexao = sqlite3.connect('vendas_online.db')

pd.read_csv('vendas_clientes.csv').to_sql('clientes', conexao, if_exists='replace',index=False)
pd.read_csv('vendas_pedidos.csv').to_sql('pedidos', conexao, if_exists='replace',index=False)
pd.read_csv('vendas_produtos.csv').to_sql('produtos', conexao, if_exists='replace',index=False)

print('Banco atualizado com clientes, pedidos e produtos!')

query = '''
SELECT c.nome AS cliente, pr.nome AS produto, p.valor_total
FROM pedidos p
JOIN clientes c ON p.id_cliente = c.id_cliente
JOIN produtos pr ON p.id_produto = pr.id_produto
'''
df_resultado=pd.read_sql_query(query,conexao)
print(df_resultado.head())

