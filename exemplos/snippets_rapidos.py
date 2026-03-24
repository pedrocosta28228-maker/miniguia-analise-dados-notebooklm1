"""
Snippets Rápidos: Operações Pandas Mais Comuns
==============================================

Cola aqui quando precisa fazer operações rápidas com Pandas.
Copie, cole e adapte!
"""

import pandas as pd
import numpy as np

# ============================================================================
# LEITURA DE DADOS
# ============================================================================

# CSV
df = pd.read_csv('arquivo.csv')
df = pd.read_csv('arquivo.csv', sep=';')  # Com separador customizado

# Excel
df = pd.read_excel('arquivo.xlsx', sheet_name='Planilha1')

# SQL
# from sqlalchemy import create_engine
# engine = create_engine('postgresql://user:password@localhost/db')
# df = pd.read_sql('SELECT * FROM tabela', engine)

# JSON
df = pd.read_json('arquivo.json')

# ============================================================================
# EXPLORAÇÃO RÁPIDA
# ============================================================================

# Informações básicas
print(df.head())              # Primeiras 5 linhas
print(df.tail())              # Últimas 5 linhas
print(df.shape)               # (linhas, colunas)
print(df.info())              # Tipos, faltantes, memória
print(df.describe())          # Estatísticas

# Colunas
print(df.columns)             # Lista de colunas
print(df.dtypes)              # Tipos de dados
print(df.isnull().sum())      # Dados faltantes por coluna

# ============================================================================
# SELEÇÃO DE DADOS
# ============================================================================

# Por coluna
df['coluna']                  # Uma coluna (retorna Series)
df[['col1', 'col2']]          # Múltiplas colunas

# Por linha
df.loc[0]                     # Primeira linha (por rótulo)
df.iloc[0]                    # Primeira linha (por posição)
df.loc[0:5]                   # Linhas 0 a 5
df.iloc[:5]                   # Primeiras 5 linhas

# Condicional
df[df['idade'] > 30]          # Onde coluna > valor
df[(df['idade'] > 30) & (df['cidade'] == 'SP')]  # E lógico (&)
df[(df['idade'] > 30) | (df['cidade'] == 'RJ')]  # OU lógico (|)
df[df['coluna'].isin(['valor1', 'valor2'])]      # Em lista

# ============================================================================
# LIMPEZA DE DADOS
# ============================================================================

# Valores faltantes
df.dropna()                   # Remove linhas com NaN
df.dropna(subset=['col1'])    # RemÊ ve NaN apenas na coluna
df.fillna(0)                  # Preenche NaN com 0
df.fillna(df.mean())          # Preenche com média
df['col'].fillna(method='ffill')  # Forward fill (último valor válido)

# Duplicatas
df.drop_duplicates()          # Remove linhas idênticas
df.drop_duplicates(subset=['id'])  # Por coluna específica

# Tipos de dados
df.astype({'col': 'int'})     # Muda tipo de coluna
pd.to_numeric(df['col'], errors='coerce')  # String para número
df['col'] = pd.to_datetime(df['col'])      # String para data

# Renomear
df.rename({'antigo': 'novo'}, axis=1)      # Colunas
df.rename(index={0: 'novo'})               # Linhas

# ============================================================================
# TRANSFORMAÇÃO DE DADOS
# ============================================================================

# Nova coluna com cálculo
df['preco_com_imposto'] = df['preco'] * 1.15

# Aplicar função
df['preco_formatado'] = df['preco'].apply(lambda x: f'R$ {x:.2f}')
df['categoria'] = df['preco'].apply(lambda x: 'Caro' if x > 100 else 'Barato')

# Função customizada
def calcular_idade(ano_nascimento):
    return 2024 - ano_nascimento

df['idade'] = df['ano_nascimento'].apply(calcular_idade)

# Limpar strings
df['nome'] = df['nome'].str.lower().str.strip()  # Minúsculo e sem espaços
df['valor'] = df['valor'].str.replace('R$ ', '')  # Remover caracteres

# ============================================================================
# AGREGAÇÃO (GROUPBY)
# ============================================================================

# Soma por grupo
df.groupby('categoria')['preco'].sum()

# Múltiplas operações
df.groupby('categoria').agg({
    'preco': ['sum', 'mean', 'count'],
    'quantidade': 'sum'
})

# Rename de colunas após agg
resultado = df.groupby('categoria')['preco'].sum()
resultado.name = 'Total'

# Múltiplas colunas de agrupamento
df.groupby(['categoria', 'regiao'])['preco'].sum()

# ============================================================================
# MERGE / JOIN
# ============================================================================

# Inner join (padrão)
df1.merge(df2, on='id')

# Left join
df1.merge(df2, on='id', how='left')

# Chave diferente
df1.merge(df2, left_on='id_df1', right_on='id_df2')

# Concatenar (empilhar)
pd.concat([df1, df2], ignore_index=True)  # Empilha verticalmente
pd.concat([df1, df2], axis=1)             # Lado a lado

# ============================================================================
# PIVOT TABLE
# ============================================================================

# Resumo multidimensional
df.pivot_table(
    values='vendas',          # O que agregar
    index='mes',              # Linhas
    columns='categoria',      # Colunas
    aggfunc='sum'             # Como agregar
)

# ============================================================================
# SAÍDA / EXPORTAÇÃO
# ============================================================================

# CSV
df.to_csv('resultado.csv', index=False)
df.to_csv('resultado.csv', sep=';')  # Com separador customizado

# Excel
df.to_excel('resultado.xlsx', sheet_name='Dados', index=False)

# SQL
# df.to_sql('tabela', engine, if_exists='replace')

# JSON
df.to_json('resultado.json', orient='records')

# ============================================================================
# OPERAÇÕES ÚTEIS
# ============================================================================

# Ordenar
df.sort_values('preco', ascending=False)
df.sort_values(['categoria', 'preco'])

# Top N
df.nlargest(10, 'preco')      # Top 10 maiores
df.nsmallest(10, 'preco')     # Top 10 menores

# Indexar
df.set_index('id')            # Use coluna como índice
df.reset_index()              # R restaure índice padrão

# Value counts
df['categoria'].value_counts()  # Frequência de valores

# Unique
df['cidade'].unique()         # Valores únicos
df['cidade'].nunique()        # Quantidade de únicos

# ============================================================================
# OPERAÇÕES VETORIZADAS (RÁPIDAS)
# ============================================================================

# ❌ LENTO - Use .apply() em último caso
resultado = []
for idx, row in df.iterrows():
    resultado.append(row['preco'] * row['quantidade'])
df['total'] = resultado

# ✅ RÁPIDO - Operações vetorizadas
df['total'] = df['preco'] * df['quantidade']

# ✅ RÁPIDO - numpy operations
df['log_preco'] = np.log(df['preco'])
df['preco_norm'] = (df['preco'] - df['preco'].mean()) / df['preco'].std()

# ============================================================================
# DEBUGGING / VERIFICAÇÃO
# ============================================================================

# Verificar dados
df.isnull().sum()             # NaN por coluna
df.duplicated().sum()         # Quantas linhas duplicadas
df['coluna'].dtype            # Tipo da coluna
df['coluna'].min(), df['coluna'].max()  # Min/max

# Print com opções
pd.set_option('display.max_rows', 100)    # Mostrar até 100 linhas
pd.set_option('display.max_columns', 20)  # Mostrar até 20 colunas
pd.set_option('display.width', 200)       # Largura do display

# Copiar DataFrame (importante!)
df_copia = df.copy()          # Create cópia independente
df_ref = df                   # Apenas referência (não copiar!)

# ============================================================================
# EXEMPLO RECOMENDADO: PIPELINE COMPLETO
# ============================================================================

# Padrão profissional
def processar_dados(caminho_arquivo):
    """Pipeline completo de processamento"""
    
    # 1. Carregar
    df = pd.read_csv(caminho_arquivo)
    
    # 2. Explorar
    print(f"Shape: {df.shape}")
    print(f"Faltantes:\n{df.isnull().sum()}")
    
    # 3. Limpar
    df = df.dropna(subset=['id'])  # Remove se ID falta
    df['preco'] = pd.to_numeric(df['preco'], errors='coerce')
    
    # 4. Transformar
    df['total'] = df['preco'] * df['quantidade']
    df['data'] = pd.to_datetime(df['data'])
    
    # 5. Agregar (amostra)
    resumo = df.groupby('categoria').agg({
        'total': 'sum',
        'quantidade': 'mean'
    })
    
    # 6. Salvar
    df.to_csv('dados_processados.csv', index=False)
    resumo.to_csv('resumo_categoria.csv')
    
    return df, resumo

# Usar:
# df, resumo = processar_dados('dados.csv')
