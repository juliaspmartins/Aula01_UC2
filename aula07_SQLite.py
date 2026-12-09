import sqlite3
import pandas as pd

conexao = sqlite3.connect('vendas_online.db')

pd.read_csv('vendas_clientes.csv').to_sql('clientes', conexao, if_exists='replace',index=False)
pd.read_csv('vendas_pedidos.csv').to_sql('pedidos', conexao, if_exists='replace',index=False)
pd.read_csv('vendas_produtos.csv').to_sql('produtos', conexao, if_exists='replace',index=False)

print('Banco atualizado com clientes, pedidos e produtos!')

query = '''
SELECT c.nome, p.data_pedido, p.valor_total
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
'''
df_resultado  =pd.read_sql_query(query, conexao)
print(df_resultado.head())

# Clientes vem do Banco SQLITE, pedidos vem do relatório CSV
df_clientes = pd.read_sql_query('SELECT * FROM clientes', conexao)
df_pedidos = pd.read_csv('vendas_pedidos.csv')

# Unindo os dois em um Dataframe pela coluna 'id_cliente'
df_unido = pd.merge(df_clientes, df_pedidos, on = 'id_cliente', how='inner')
print("\n Relatório com merge:")
print(df_unido[['nome', 'data_pedido','valor_total']].head())

#Jeito mais fácil - Bônus
query_3_tabelas = query = '''
SELECT c.nome AS cliente, pr.nome AS produto, p.valor_total
FROM pedidos p
JOIN clientes c ON p.id_cliente = c.id_cliente
JOIN produtos pr ON p.id_produto = pr.id_produto
LIMIT 5;
'''

df_3_tabelas = pd.read_sql_query(query_3_tabelas, conexao)
print("\nRelatório 3")
print(df_3_tabelas)

#DESAFIO 07/12/2026

#Desafio 01 - Lista o nome da cliente, data e valor dos pedidos acima de R$ 1.000, ordenando do maior para o menor.​

q1 = '''
SELECT c.nome, p.data_pedido, p.valor_total
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
WHERE p.valor_total > 1000
ORDER BY p.valor_total DESC
'''

df_q1 = pd.read_sql_query(q1, conexao)
print("\nResultado desafio 01:")
print(df_q1)

#Desafio 02 - Descubrir quanto cada cliente gastou no total (SUM) e mostre o Top 5.​

q2 = '''
SELECT c.nome, COUNT (p.id_pedido) AS qtd, SUM (p.valor_total) AS total
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
GROUP BY c.nome
ORDER BY total DESC LIMIT 5
'''
df_q2 = pd.read_sql_query(q2, conexao)
print("\nResultado desafio 02:")
print(df_q2)

#Desafio 03 - Juntar pedidos + produtos e ver qual categoria faturou mais

q3 = '''
SELECT pr.categoria, COUNT (p.id_pedido) AS vendas, SUM (p.valor_total) AS total
FROM pedidos p
JOIN produtos pr ON p.id_produto = pr.id_produto
GROUP BY pr.categoria
ORDER BY total DESC LIMIT 5
'''
df_q3 = pd.read_sql_query(q3, conexao)
print("\nResultado desafio 03:")
print(df_q3)