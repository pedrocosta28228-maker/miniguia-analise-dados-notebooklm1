"""
Exemplos Práticos: Análise de Dados com Python
================================================

Este arquivo contém exemplos reais dos conceitos documentados
no miniguia. Execute para ver os conceitos em ação!

Requisitos: pip install pandas numpy matplotlib seaborn
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from io import StringIO

print("=" * 60)
print("EXEMPLOS PRÁTICOS: ANÁLISE DE DADOS COM PYTHON")
print("=" * 60)

# ============================================================================
# EXEMPLO 1: Criando e Explorando um DataFrame
# ============================================================================
print("\n📊 EXEMPLO 1: Criando e Explorando um DataFrame\n")

# Criando dados de exemplo (vendas de loja fictícia)
dados_vendas = {
    'data': pd.date_range('2024-01-01', periods=30, freq='D'),
    'categoria': ['Eletrônicos', 'Roupas', 'Alimentos'] * 10,
    'quantidade': np.random.randint(5, 50, 30),
    'preco_unitario': np.random.uniform(10, 500, 30),
    'regiao': ['Norte', 'Sul', 'Leste', 'Oeste'] * 7 + ['Norte', 'Sul']
}

df = pd.DataFrame(dados_vendas)

print("✅ DataFrame Criado!")
print(f"\nShape: {df.shape} (30 linhas, 5 colunas)")
print(f"\nTipos de dados:\n{df.dtypes}\n")
print("Primeiras 5 linhas:")
print(df.head())

# ============================================================================
# EXEMPLO 2: Limpeza de Dados
# ============================================================================
print("\n\n🧹 EXEMPLO 2: Limpeza de Dados\n")

# Calcular valor total
df['valor_total'] = df['quantidade'] * df['preco_unitario']

# Simular alguns dados faltantes
df.loc[5, 'preco_unitario'] = np.nan
df.loc[10, 'quantidade'] = np.nan

print("❌ Dados com NaN (valores faltantes):")
print(f"Linhas com NaN: {df.isnull().sum().sum()} valores")
print(df.loc[[5, 10]])

# Limpar dados
df_limpo = df.dropna()
print(f"\n✅ Após remover NaN: {df_limpo.shape[0]} linhas (removidas 2)")

# ============================================================================
# EXEMPLO 3: Transformação e Cálculos
# ============================================================================
print("\n\n🔄 EXEMPLO 3: Transformação de Dados\n")

# Criar coluna de margem (simulada)
df_limpo['margem_estimada'] = df_limpo['valor_total'] * 0.30

# Adicionar categoria de valor
def categorizar_venda(valor):
    if valor < 500:
        return 'Pequena'
    elif valor < 1500:
        return 'Média'
    else:
        return 'Grande'

df_limpo['tamanho_venda'] = df_limpo['valor_total'].apply(categorizar_venda)

print("Dados transformados:")
print(df_limpo[['categoria', 'valor_total', 'tamanho_venda']].head(10))

# ============================================================================
# EXEMPLO 4: Agregação e GroupBy
# ============================================================================
print("\n\n📊 EXEMPLO 4: Agregação por Categoria\n")

vendas_por_categoria = df_limpo.groupby('categoria').agg({
    'valor_total': ['sum', 'mean', 'count'],
    'quantidade': 'sum'
}).round(2)

vendas_por_categoria.columns = ['Total ($)', 'Média ($)', 'Qtd Vendas', 'Items']
print(vendas_por_categoria)

# ============================================================================
# EXEMPLO 5: Visualização de Dados
# ============================================================================
print("\n\n📈 EXEMPLO 5: Criando Visualizações\n")

# Criar figura com múltiplos subplots
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Plot 1: Vendas por Categoria
vendas_cat = df_limpo.groupby('categoria')['valor_total'].sum().sort_values(ascending=False)
axes[0, 0].bar(vendas_cat.index, vendas_cat.values, color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
axes[0, 0].set_title('Vendas Totais por Categoria')
axes[0, 0].set_ylabel('Valor ($)')

# Plot 2: Quantidade vendida por região
vendas_regiao = df_limpo.groupby('regiao')['quantidade'].sum()
axes[0, 1].barh(vendas_regiao.index, vendas_regiao.values, color='#95E1D3')
axes[0, 1].set_title('Quantidade Vendida por Região')
axes[0, 1].set_xlabel('Quantidade (units)')

# Plot 3: Distribuição de valores de venda
axes[1, 0].hist(df_limpo['valor_total'], bins=15, color='#A8E6CF', edgecolor='black')
axes[1, 0].set_title('Distribuição de Valores de Vendas')
axes[1, 0].set_xlabel('Valor da Venda ($)')
axes[1, 0].set_ylabel('Frequência')

# Plot 4: Tendência temporal
vendas_por_dia = df_limpo.groupby('data')['valor_total'].sum()
axes[1, 1].plot(vendas_por_dia.index, vendas_por_dia.values, marker='o', linewidth=2, color='#FFD93D')
axes[1, 1].set_title('Tendência de Vendas ao Longo do Tempo')
axes[1, 1].set_xlabel('Data')
axes[1, 1].set_ylabel('Vendas Diárias ($)')
axes[1, 1].tick_params(axis='x', rotation=45)

plt.tight_layout()
print("✅ Gráficos criados com sucesso!")
print("(Os gráficos seriam exibidos em um ambiente Jupyter)")

# ============================================================================
# EXEMPLO 6: Insights e Estatísticas
# ============================================================================
print("\n\n💡 EXEMPLO 6: Extraindo Insights\n")

print("📈 ESTATÍSTICAS DESCRITIVAS:")
print(df_limpo['valor_total'].describe().round(2))

print("\n🏆 TOP 5 MAIORES VENDAS:")
top_5 = df_limpo.nlargest(5, 'valor_total')[['data', 'categoria', 'valor_total', 'regiao']]
print(top_5.to_string())

print("\n📊 RESUMO POR REGIÃO:")
resumo_regiao = df_limpo.groupby('regiao').agg({
    'valor_total': ['sum', 'mean', 'count']
}).round(2)
resumo_regiao.columns = ['Total', 'Média', 'Vendas']
print(resumo_regiao)

# ============================================================================
# EXEMPLO 7: Exportando Resultados
# ============================================================================
print("\n\n💾 EXEMPLO 7: Salvando Resultados\n")

# Salvar em CSV
df_limpo.to_csv('vendas_analise.csv', index=False)
print("✅ Arquivo 'vendas_analise.csv' salvo com sucesso!")

# Salvar resumo em Excel (se openpyxl instalado)
try:
    with pd.ExcelWriter('resumo_vendas.xlsx', engine='openpyxl') as writer:
        df_limpo.to_excel(writer, sheet_name='Dados', index=False)
        vendas_por_categoria.to_excel(writer, sheet_name='Resumo por Categoria')
    print("✅ Arquivo 'resumo_vendas.xlsx' salvo com sucesso!")
except:
    print("⚠️  openpyxl não instalado. Pulando exportação para Excel.")

print("\n" + "=" * 60)
print("✨ Exemplos finalizados! Agora pratique com seus próprios dados.")
print("=" * 60)
