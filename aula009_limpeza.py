# ==============================================================================
# AULA 09 (UC 2) — PARTE 1 (GUIADA EM SALA): LIMPEZA DE DADOS COM PANDAS
# ==============================================================================
# Este script acompanha EXATAMENTE o passo a passo dos Slides 10 a 16.
# Execute dentro da pasta onde está o arquivo treinamento_alunos.csv.

# --- SLIDE 10: Etapa 1 — Leitura segura com csv.reader ---
import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

linhas = []
with open('treinamento_alunos.csv', 'r', encoding='latin-1') as f:
    for partes in csv.reader(f):
        if len(partes) == 6:  # Corrige Lucas Ferrão ('850', '00')
            partes = partes[:3] + [f'{partes[3]}.{partes[4]}'] + [partes[5]]
        linhas.append(partes)

df = pd.DataFrame(linhas[1:], columns=linhas[0])
print(f'Linhas carregadas (brutas): {len(df)}')

# --- SLIDE 11: Etapa 2 — Renomear colunas, espaços e acentos quebrados ---
df.columns = ['id', 'nome', 'data_nasc', 'mensalidade', 'curso']


def corrigir_texto(texto):
    texto = str(texto).strip()
    if '\\x' in texto:
        texto = texto.encode('latin-1').decode('unicode_escape')
        texto = texto.encode('latin-1').decode('utf-8')
    return texto


df['nome'] = df['nome'].apply(corrigir_texto)
df['curso'] = df['curso'].apply(corrigir_texto)

# --- SLIDE 12: Etapa 3 — Limpar moeda (BR vs. US) e converter tipos ---
def limpar_valor(valor):
    texto = str(valor).replace('R$', '').strip()
    if ',' in texto:  # Padrão BR: tira milhar e troca vírgula
        texto = texto.replace('.', '').replace(',', '.')
    return texto


df['mensalidade'] = pd.to_numeric(
    df['mensalidade'].apply(limpar_valor), errors='coerce'
)
df['id'] = pd.to_numeric(df['id'], errors='coerce')

# --- SLIDE 13: Etapa 4 — Padronizar datas mistas e tratar nulos ---
df['data_nasc'] = pd.to_datetime(
    df['data_nasc'], dayfirst=True, format='mixed', errors='coerce'
)
print('Datas inválidas/vazias:', df['data_nasc'].isna().sum())

df['data_fmt'] = df['data_nasc'].dt.strftime('%d/%m/%Y')
df['data_fmt'] = df['data_fmt'].fillna('DATA INVÁLIDA')

# --- SLIDE 14: Etapa 5 — Conferir ANTES, remover duplicata e erro de teste ---
media_antes = np.mean(df['mensalidade'])
mediana_antes = np.median(df['mensalidade'])
dist_antes = (media_antes - mediana_antes) / mediana_antes
print(f'ANTES  -> Média: R$ {media_antes:,.2f} | Mediana: R$ {mediana_antes:,.2f} | Distância: {dist_antes * 100:.2f}%')

df = df.drop_duplicates(subset=['nome', 'data_nasc', 'mensalidade', 'curso'])
df_limpo = df[df['mensalidade'] < 50000].copy()

# --- SLIDE 15: Ponte com a Aula 08 — Média vs. Mediana DEPOIS de limpar ---
media = np.mean(df_limpo['mensalidade'])
mediana = np.median(df_limpo['mensalidade'])
distancia = (media - mediana) / mediana
print(f'DEPOIS -> Média: R$ {media:,.2f} | Mediana: R$ {mediana:,.2f} | Distância: {distancia * 100:.2f}%')

if abs(distancia) <= 0.10:
    print('Diagnóstico: A média É confiável! (distância <= 10%)')
elif abs(distancia) < 0.25:
    print('Diagnóstico: Influência moderada de valores extremos.')
else:
    print('Diagnóstico: Média NÃO confiável!')

print('\nTabela Final Limpa:')
print(df_limpo[['id', 'nome', 'data_fmt', 'mensalidade', 'curso']].to_string(index=False))

# --- SLIDE 16: Etapa 6 — Salvar CSV limpo e Gráfico de Barras (plt.barh) ---
df_limpo[['id', 'nome', 'data_fmt', 'mensalidade', 'curso']].to_csv(
    'alunos_limpos.csv', index=False, encoding='utf-8-sig'
)

df_ord = df_limpo.sort_values(by='mensalidade')
plt.barh(df_ord['nome'], df_ord['mensalidade'], color='#008080')
plt.axvline(media, color='#292255', linestyle='--', label=f'Média: R$ {media:.2f}')
plt.title('Mensalidades após Limpeza')
plt.xlabel('Mensalidade (R$)')
plt.legend()
plt.tight_layout()
plt.show()
