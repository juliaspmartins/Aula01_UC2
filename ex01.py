import pandas as pd

idades_lista = [25, 30, 22, 28]

idades_series = pd.Series([25, 30, 22, 28])

print(f"Lista:\n{idades_lista}\n")
print(f"Series:\n{idades_series}\n")

<<<<<<< HEAD

idades_series = pd.Series([25, 30, 22, 28])

print(f"Lista:\n{idades_lista}\n")
print(f"Series:\n{idades_series}\n")

=======
>>>>>>> a9e097b5dbf38c88338b5208bd8a565c724b3e28
notas = pd.Series([9.5, 8.0, 7.5, 9.0], index=['João','Maria','Pedro','Ana'])

print(notas['Maria'])      # Acessando a nota da Maria pelo rótulo
print(notas.iloc[2])       # Acessando a nota de Pedro pela posição
print(notas.mean())        # Calculando a médias das notas
print(notas[notas >= 8])    # Filtrando as notas maiores que 8
print(notas.describe())    # Estatísticoas descritivas das notas


# Operações aritméticas e entre duas series

#Aumentas todas as notas em 10% de uma vez só
notas_ajustadas = notas * 1.10
print(notas_ajustadas)

#Comparar com uma segunda series
notas_exame_final = pd.Series([10, 7.5, 8.0, 9.5], index =['João', 'Maria','Pedro','Ana'])
diferenca = notas_exame_final - notas_ajustadas

print(diferenca)

#DataFrames: lendo planilhas do excel 

df = pd.read_excel('base_invest.xlsx') #Lê a planilha Excel da pasta

print(df.head()) #Exibe as 5 primeiras linhas

#Abrir aba de planilhas do excel diferentes
df_transacoes = pd.read_excel('base_invest_xlsx', sheet_name='Transacoes')

df_ativo = pd.read_excel('base_invest_xlsx', sheet_name='Ativo')

print(df_transacoes.head())
print(df_ativo.head())