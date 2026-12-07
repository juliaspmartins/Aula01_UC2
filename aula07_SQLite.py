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

#Clientes vem do Banco SQLITE,pedidos vem do relatório CSV
df_clientes = pd.read_sql_query('SELECT * FROM clientes', conexao)
df_pedidos = pd.read_csv('vendas_pedidos.csv')

# Unindo os dois em um Dataframe pela coluna 'id_cliente'
df_unido = pd.merge(df_clientes, df_pedidos, on = 'id_cliente', how='inner')
print("\n Relatório com merge:")
print(df_unido[['nome', 'data_pedido','valor_total']].head())
