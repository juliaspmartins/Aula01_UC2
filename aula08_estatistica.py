import sqlite3, pandas as pd, numpy as np, matplotlib.pyplot as plt 

# Conecta no banco que já criamos na Aula 07

conexao = sqlite3.connect('vendas_online.db')

df_produtos = pd.read_sql_query('SELECT * FROM produtos', conexao)

# Converte a coluna 'preco' (Series) para Array NumPy​
precos_array = df_produtos['preco'].to_numpy()

print(type(precos_array), '--> Total: ', len(precos_array))

# Calculando a distância no preço das lojas
media = np.mean(precos_array)
mediana = np.median(precos_array)
distancia = (media - mediana) / mediana

print(f'Média:     R$ {media:.2f}')
print(f'Mediana:   R$ {mediana:.2f}')
print(f'Distância: {distancia * 100:.2f}')

if abs(distancia) <= 0.10:    # Até 10%​
    print('A média é confiável!')
elif abs(distancia) < 0.25:   # Entre 10% e 25%​
    print('Influência moderada de valores extremos.')
else:                         # 25% ou mais​
    print('Média NÃO confiável! Use a mediana como referência.')
    
plt.hist(precos_array, bins=20, color='#008080', edgecolor ='white')
plt.title('Distribuição dos Preços dos Produtos')
plt.xlabel('Preço (R$)')
plt.ylabel('Quantidade de Produtos')
plt.show()

# Atividade 01

conexao=sqlite3.connect('vendas_online.db')
df_pedidos = pd.read_sql_query('SELECT * FROM pedidos', conexao)
conexao.close()

vt_array = df_pedidos['valor_total'].to_numpy() 

print(type(vt_array), '--> Total: ', len(vt_array))

# Calculando a distância 

media = np.mean(vt_array)
mediana = np.median(vt_array)
distancia = (media - mediana) / mediana

print(f'Média:     R$ {media:.2f}')
print(f'Mediana:   R$ {mediana:.2f}')
print(f'Distância: {distancia * 100:.2f}')

if abs(distancia) <= 0.10:    # Até 10%​
    print('A média é confiável!')
elif abs(distancia) < 0.25:   # Entre 10% e 25%​
    print('Influência moderada de valores extremos.')
else:                         # 25% ou mais​
    print('Média NÃO confiável! Use a mediana como referência.')
    
plt.hist(vt_array, bins=20, color='#008080', edgecolor ='white')
plt.title('Distribuição dos Preços dos Pedidos')
plt.xlabel('Preço (R$)')
plt.ylabel('Quantidade de Pedidoss')
plt.show()

         
    
