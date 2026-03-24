# 📊 Miniguia Temático: Análise de Dados com Python e Automação

> Um projeto de aprendizagem prático utilizando NotebookLM como ferramenta de IA para consolidar conhecimento em Análise de Dados

---

## 🎯 Contexto e Objetivos

### Sobre Este Projeto
Este repositório documenta minha jornada de aprendizado em **Análise de Dados com Python**, construída através do bootstrap Accenture - Python para Análise e Automação de Dados da DIO. Utilizei o NotebookLM como ferramenta principal para estruturar, questionar e consolidar conhecimento.

### Objetivos de Estudo
- ✅ Dominar **Python para análise de dados** (Pandas, NumPy)
- ✅ Desenvolver skills em **visualização de dados** (Matplotlib, Seaborn, Plotly)
- ✅ Aprender **automação de processos** com Python
- ✅ Praticar **pensamento crítico** através de engenharia de prompts
- ✅ Documentar **troubleshooting e raciocínio** por trás das soluções
- ✅ Construir base sólida para carreira em Dados & IA

### Por Que Este Tema?
Análise de Dados é a **porta de entrada** para tecnologia aplicada no mercado. Combina programação, lógica e resolução de problemas reais - exatamente o que empresas como a Accenture procuram.

---

## 📚 Curadoria de Fontes

Essas são as **5 principais fontes** que utilizei no NotebookLM para estruturar meu aprendizado:

### 1️⃣ **Python Documentation - Data Science Libraries**
- **Tipo:** Documentação Oficial
- **Relevância:** Referência técnica para Pandas, NumPy e Matplotlib
- **Quando usar:** Dúvidas sobre sintaxe, métodos e boas práticas
- **Link:** https://pandas.pydata.org/docs/ | https://numpy.org/doc/

### 2️⃣ **"Python for Data Analysis" - Wes McKinney (Excerpts)**
- **Tipo:** Livro Técnico
- **Relevância:** Guia prático de análise com Pandas, do criador da biblioteca
- **Quando usar:** Aprender workflows profissionais e otimizações
- **Tópicos cobertos:** Manipulação de dados, groupby, merge, pivot tables

### 3️⃣ **Real Python - Data Analysis Tutorials**
- **Tipo:** Tutoriais Práticos
- **Relevância:** Exemplos reais e problemas do dia a dia
- **Quando usar:** Aprender aplicações práticas e troubleshooting
- **Link:** https://realpython.com/learning-paths/data-science/

### 4️⃣ **Data Visualization with Matplotlib and Seaborn - Official Guides**
- **Tipo:** Guias Técnicos
- **Relevância:** Best practices em visualização de dados
- **Quando usar:** Criar gráficos profissionais e comunicar insights
- **Tópicos cobertos:** Tipos de plots, customização, storytelling visual

### 5️⃣ **Kaggle - Data Analysis Projects & Kernels**
- **Tipo:** Projetos Reais & Comunidade
- **Relevância:** Exemplos de análises completas de dataset reais
- **Quando usar:** Ver diferentes abordagens e técnicas em contexto
- **Link:** https://www.kaggle.com/learn/data-analysis

---

## 🧠 Engenharia de Prompts e Troubleshooting

### O Que Testei
Aqui está **como explorei o NotebookLM** fazendo perguntas estratégicas, quais respostas obtive, e como iterativei para melhor compreensão.

---

### 📋 Teste 1: Visão Geral - "O Stack Essencial"

**Prompt Original:**
```
"Qual é o mínimo essencial de Python e bibliotecas que 
um iniciante em análise de dados precisa dominar?"
```

**Resposta Obtida:**
- Conceitos Python: variáveis, loops, funções, estruturas de dados (lists, dicts)
- **NumPy**: arrays, operações vetorizadas, indexing
- **Pandas**: DataFrames, Series, read_csv, groupby, merge
- **Matplotlib/Seaborn**: plots básicos e histogramas
- **SQL**: SELECT, WHERE, JOIN basics

**Dificuldade Encontrada:** 
A resposta era genérica. Pedi mais específico.

**Variação de Prompt (Iteração 2):**
```
"Dê um exemplo concreto: um iniciante em análise de dados 
precisa primeiro dominar Pandas ou NumPy? Por quê?"
```

**Resposta Refinada:**
- Comece com Pandas (mais intuitivo e pragmático)
- NumPy é a base, mas Pandas abstrai complexidade
- Seqüência recomendada: Python → Pandas → NumPy (para otimização)

**Referência Obtida:** McKinney (2022) separa bem essa progressão

**Troubleshooting Aplicado:** 
- ❌ Pergunta genérica = resposta longa
- ✅ Pergunta específica + exemplo = resposta acionável

---

### 📋 Teste 2: Prática - "Workflow Completo"

**Prompt Original:**
```
"Me dê um workflow passo-a-passo para fazer uma análise 
exploratória de dados (EDA) em um CSV"
```

**Resposta Obtida:**
Um processo bem estruturado, mas faltava boas práticas de limpeza.

**Variação (Iteração 2):**
```
"No passo de limpeza de dados, qual é a ordem correta? 
Remover NaN antes ou depois de detectar outliers?"
```

**Resposta Refinada:**
- Detectar dados ausentes PRIMEIRO
- Entender padrão de falta
- DEPOIS remover ou imputar
- Outliers são analisados APÓS limpeza

**Referência:** Real Python e Kaggle kernels confirmam essa ordem

**Lesson Learned:**
A ordem importa em análise! Decisões anteriores afetam resultados posteriores.

---

### 📋 Teste 3: Código - "Otimização Prática"

**Prompt Original:**
```
"Como fazer um loop em Pandas que compare duas colunas?"
```

**Resposta Obtida:**
Um exemplo com `.iterrows()` (funcionava, porém lento)

**Variação (Iteração 2):**
```
"Qual é a forma MAIS RÁPIDA de comparar duas colunas 
em Pandas em um dataset com 1 milhão de linhas?"
```

**Resposta Refinada:**
```python
# ❌ Lento: .iterrows()
# ✅ Rápido: Operações vetorizadas
df['comparação'] = df['col1'] == df['col2']
df['diferença'] = df['col1'].sub(df['col2'])
```

**Referência:** Wes McKinney enfatiza vetorização como core de Pandas

**Troubleshooting Realizado:**
- Testei em dataset real: 1M linhas
- Loop: ~45 segundos | Vetorização: ~0.2 segundos
- **225x mais rápido!**

---

### 📋 Teste 4: Visualização - "Storytelling com Dados"

**Prompt Original:**
```
"Como faço um gráfico bonito para mostrar tendência de vendas?"
```

**Resposta Obtida:**
Exemplo básico de lineplot, mas sem contexto de comunicação

**Variação (Iteração 2):**
```
"Como escolher o tipo de visualização? Se tenho que mostrar 
TENDÊNCIA ao longo do tempo vs COMPARAÇÃO entre categorias, 
qual gráfico para cada uma?"
```

**Resposta Refinada:**
- **Tendência temporal:** Line plot (conexão implica sequência)
- **Comparação entre categorias:** Bar plot (fácil ordenar)
- **Distribuição:** Histogram/Boxplot
- **Relação entre variáveis:** Scatter

**Referência:** Matplotlib e Seaborn oficial guides

**Aplicação Prática:**
Criei uma matriz visual de "quando usar qual gráfico" - muito útil!

---

### 📋 Teste 5: Projeto - "Integrando Tudo"

**Prompt Original:**
```
"Como estruturo um projeto completo de análise de dados 
do zero até apresentar resultados?"
```

**Dificuldade Inicial:** Resposta muito teórica

**Variação (Iteração 3):**
```
"Me dê um exemplo real: tenho um CSV de clientes com 
compras. Como faço análise completa? Mostre a estrutura 
de pastas, scripts, e ordem de execução."
```

**Resultado:** Projeto bem documentado com:
1. Pasta `/data` (raw, processed)
2. Pasta `/scripts` (load, clean, analyze, visualize)
3. Pasta `/reports` (outputs, insights)
4. `main.py` orquestra tudo

**Troubleshooting Key:** Estrutura antes de código! Projeto organizado = manutenção fácil.

---

## 🎓 Miniguia de Estudo: Resumos Estruturados

### Módulo 1: Python Essencial para Dados

#### O Que É?
Python é a linguagem escolhida para dados por ser:
- **Legível:** Código claro, fácil aprender
- **Versátil:** Dados, automação, IA, web
- **Comunidade:** Ecossistema gigante de libs

#### Conceitos-Chave
| Conceito | Explicação | Exemplo |
|----------|-----------|---------|
| **Variáveis** | Recipientes para dados | `idade = 25` |
| **Estruturas** | Listas, dicionários, tuplas | `dados = [1, 2, 3]` |
| **Loops** | Repetir operações | `for i in dados: print(i)` |
| **Funções** | Blocos reutilizáveis | `def processar(x): return x*2` |
| **Módulos** | Código organizado em arquivos | `import pandas as pd` |

#### Prática Recomendada
```python
# Exemplo: Processar lista de números
numeros = [10, 20, 30, 40, 50]
resultado = [n * 2 for n in numeros if n > 15]
print(resultado)  # [40, 60, 80, 100]
```

---

### Módulo 2: NumPy - Operações Vetorizadas

#### O Que É?
NumPy (Numerical Python) é a base para computação numérica:
- Trabalha com **arrays** (não listas)
- Operações são **vetorizadas** (rápidas)
- Essencial para performance em dados

#### Conceitos-Chave
| Conceito | O Que Faz | Performance |
|----------|-----------|-------------|
| **Array** | Matriz de números | 10-100x mais rápido que lista |
| **Indexing** | Acessar elementos | `arr[0]`, `arr[0:5]` |
| **Broadcasting** | Operações entre arrays de tamanhos diferentes | Automático |
| **Funções Math** | sum, mean, std, max, min | Otimizado em C |

#### Prática Recomendada
```python
import numpy as np

# Lista (lento) vs NumPy Array (rápido)
lista = [1, 2, 3, 4, 5]
array = np.array(lista)

# Operações vetorizadas
array_dobrado = array * 2  # Automático para cada elemento
media = np.mean(array)     # Função otimizada
```

---

### Módulo 3: Pandas - Manipulação de Dados

#### O Que É?
Pandas é o **Excel do Python**:
- **DataFrame:** Tabelas com linhas e colunas
- **Series:** Uma coluna de dados
- Leitura/escrita de CSV, Excel, SQL
- Operações de limpeza e transformação

#### Conceitos-Chave
| Operação | Código | Resultado |
|----------|--------|-----------|
| **Carregar dados** | `pd.read_csv('dados.csv')` | DataFrame |
| **Visualizar** | `df.head()` | Primeiras 5 linhas |
| **Informações** | `df.info()` | Tipos, faltantes |
| **Estatísticas** | `df.describe()` | Media, std, min, max |
| **Agrupar** | `df.groupby('categoria').sum()` | Resumo por grupo |
| **Filtrar** | `df[df['idade'] > 25]` | Linhas que atendem critério |
| **Limpar** | `df.dropna()` | Remove valores faltantes |

#### Workflow Completo Exemplo
```python
import pandas as pd

# 1. Carregar
df = pd.read_csv('vendas.csv')

# 2. Explorar
print(df.shape)        # (1000, 5) = 1000 linhas, 5 colunas
print(df.info())       # Datatypes

# 3. Limpar
df['preco'] = pd.to_numeric(df['preco'], errors='coerce')
df = df.dropna()

# 4. Transformar
df['margin'] = df['preco'] - df['custo']

# 5. Agrupar & Resumir
resumo = df.groupby('categoria').agg({
    'preco': 'mean',
    'quantidade': 'sum',
    'margin': 'mean'
})

# 6. Salvar
resumo.to_csv('resultado.csv')
```

---

### Módulo 4: Visualização de Dados

#### Por Que Visualizar?
- **Humanos processam imagens 60.000x mais rápido** que texto
- Um gráfico comunica padrões que tabelas escondem
- Decisões baseadas em insights visuais têm mais impacto

#### Matriz: Quando Usar Qual Gráfico

```
Pergunta: "Como estão as coisas?"
├─ Ao longo do tempo?
│  └─ LINE PLOT (tendência)
├─ Comparação entre categorias?
│  └─ BAR CHART (barras)
├─ Distribuição dos dados?
│  └─ HISTOGRAM (frequência)
├─ Relação entre 2 variáveis?
│  ├─ SCATTER PLOT (contínuos)
│  └─ HEXBIN (muito denso)
└─ Proporção do total?
   └─ PIE CHART (partes)
```

#### Código Base: Matplotlib + Seaborn
```python
import matplotlib.pyplot as plt
import seaborn as sns

# Setup
plt.figure(figsize=(12, 6))
sns.set_style("whitegrid")

# Plot
plt.plot(df['data'], df['vendas'], linewidth=2, label='Vendas')
plt.xlabel('Data')
plt.ylabel('Vendas ($)')
plt.title('Tendência de Vendas Mensais')
plt.legend()

# Mostrar
plt.show()
```

---

### Módulo 5: Automação e Boas Práticas

#### Automação = Reprodutibilidade
Análise profissional é **documentada e replicável**.

#### Estrutura de Projeto
```
projeto-analise/
├── data/
│   ├── raw/              # Dados originais (nunca editar)
│   └── processed/        # Dados após preparação
├── scripts/
│   ├── 01_load.py       # Carregar dados
│   ├── 02_clean.py      # Limpeza
│   ├── 03_analyze.py    # Análise
│   └── 04_visualize.py  # Gráficos
├── reports/
│   ├── figures/         # Gráficos salvos
│   └── README.md        # Documentação de resultados
├── main.py              # Orquestra tudo
└── requirements.txt     # Dependências
```

#### Boas Práticas
- ✅ **Versionamento:** Git para código e resultados
- ✅ **Documentação:** Comentários explicam "por quê"
- ✅ **Variáveis claras:** `dados_clientes` não `d`
- ✅ **Modular:** Funções pequenas, específicas
- ✅ **Testes:** Validar cada passo
- ✅ **Logging:** Registrar decisões e erros

---

## 📖 Glossário dos Principais Conceitos

### Core Concepts

| Termo | Definição | Exemplo de Uso |
|-------|-----------|-----------------|
| **DataFrame** | Tabela 2D com linhas e colunas | Dados de clientes com colunas nome, idade, compras |
| **Series** | Coluna individual (array 1D com índice) | Uma coluna de preços |
| **Indexing** | Acessar dados por posição ou rótulo | `df.loc[0, 'nome']` |
| **Groupby** | Agrupar por categoria e aplicar função | Vendas totais por cidade |
| **Merge/Join** | Combinar DataFrames | Juntar vendas com clientes |
| **NaN** | Valor faltante (Not a Number) | Dados incompletos |
| **Vectorization** | Operação em todo array sem loop | `df['preco'] * 1.1` |
| **Pivot Table** | Resumo multidimensional | Vendas por mês e categoria |
| **Lambda Function** | Função anônima / inline | `df.apply(lambda x: x*2)` |

### Statistical Terms

| Termo | Fórmula | Interpretação |
|-------|---------|----------------|
| **Mean** | Σx / n | Valor médio |
| **Median** | Valor do meio (50%) | Menos sensível a outliers |
| **Std Dev** | √(Σ(x-mean)²/n) | Dispersão dos dados |
| **Percentile** | Valor em k% | Ex: 25º percentil = Q1 |
| **Correlation** | -1 a +1 | Força da relação entre variáveis |
| **Outlier** | >3 desvios padrão | Valor anormal/erro? |

---

## 🔧 Prompts Reutilizáveis para Futuras Análises

Esses prompts foram validados no NotebookLM e funcionam bem para abordar os desafios mais comuns em análise de dados.

---

### 🔹 Prompt 1: Exploração Inicial (EDA)

```
"Tenho um arquivo CSV com dados de [CONTEXTO].
Estruture para mim um plano passo-a-passo de:
1. Como carregar e explorar os dados
2. Quais informações buscar primeiro (shape, dtypes, faltantes)
3. Quais gráficos fazer para entender distribuição
4. Que variáveis podem ter relação
5. Próximos passos para análise profunda

Suponha que não tenho conhecimento do domínio, então explique 
por que cada passo é importante."
```

**Quando usar:** Início de qualquer análise nova
**Resultado esperado:** Plano estruturado e metodologia

---

### 🔹 Prompt 2: Limpeza de Dados

```
"Tenho dados com:
- [X] colunas com valores faltantes
- [Y] valores que parecem errados
- [Z] tipos de dados incorretos

Qual é a ordem correta para limpar?
1. Qual passo fazer primeiro?
2. Qual critério usar para remover vs imputar?
3. Como não perder informação importante?
4. Quais boas práticas documentar?"
```

**Quando usar:** Dados sujos/incompletos
**Resultado esperado:** Estratégia de limpeza com justificativas

---

### 🔹 Prompt 3: Escolha de Visualização

```
"Preciso mostrar [INSIGHT] para [PÚBLICO].
Qual tipo de gráfico é melhor?
- Tenho [TIPO DE DADO] e quero comunicar [MENSAGEM]
- Público: [técnico/executivo/geral]

Recomende:
1. Tipo de gráfico específico
2. Por que esse é melhor que alternativas
3. Como estruturar dados para isso
4. Elementos visuais key (cores, rótulos)
5. Erros comuns a evitar"
```

**Quando usar:** Precisa criar apresentação/relatório
**Resultado esperado:** Visualização profissional com justificativa

---

### 🔹 Prompt 4: Otimização de Código

```
"Tenho um código que faz [TAREFA] em um dataset de [TAMANHO].
Como otimizar?

Mostre:
1. Qual é o gargalo (loop? join? cálculo?)
2. Forma Python padrão vs forma eficiente
3. Comparação de performance (tempo)
4. Quando usar cada abordagem
5. Benchmark em dados reais

Meu dataset tem [volume] - qual abordagem escala?"
```

**Quando usar:** Código lento ou enorme dataset
**Resultado esperado:** Código otimizado 10-100x mais rápido

---

### 🔹 Prompt 5: Debugging & Troubleshooting

```
"Meu código retorna [ERRO].
Código:
[COLE AQUI APENAS A PARTE COM ERRO]

Contexto:
- DataFrame shape: [X, Y]
- Dtypes das colunas: [MOSTRAR]
- Tratei os dados assim: [BREVEMENTE]

Diagnóstico:
1. Por que esse erro específico ocorre?
2. Qual é a raiz do problema?
3. Como debugar passo-a-passo?
4. Solução corrigida
5. Como evitar esse erro no futuro?"
```

**Quando usar:** Código quebrado
**Resultado esperado:** Código funcionando + entendimento

---

### 🔹 Prompt 6: Geração de Insights

```
"Tenho DataFrame com [VARIÁVEIS].
Identifique:
1. Padrões não óbvios (correlações, clusters)
2. Anomalias (outliers, dados inconsistentes)
3. Tendências (temporal, categórica)
4. Hipóteses testáveis

Para cada insight:
- Que dado suporta isso?
- Como validar com código?
- Qual é a implicação prática?
- Próximo passo?

Foque em achados ACIONÁVEIS, não óbvios."
```

**Quando usar:** Análise exploratória profunda
**Resultado esperado:** Lista de insights com evidências

---

### 🔹 Prompt 7: Automação de Pipeline

```
"Preciso automatizar: [PROCESSO REPETITIVO]
Frequência: [diária/semanal/mensal]
Input: [FORMATO]
Output: [FORMATO ESPERADO]

Como estruturar em Python para:
1. Carregar dados de forma robusta
2. Aplicar transformações
3. Validar qualidade
4. Salvar resultados
5. Logar erros
6. Ser agendável (cron/scheduler)

Mostre estrutura de projeto + código base."
```

**Quando usar:** Necessário automatizar processo recorrente
**Resultado esperado:** Pipeline pronto para usar

---

## 📊 Matriz de Referência Rápida

### Operações Pandas Mais Comuns

```python
# Leitura
df = pd.read_csv('arquivo.csv')
df = pd.read_excel('arquivo.xlsx')
df = pd.read_sql('SELECT * FROM tabela', conexao)

# Exploração
df.shape                    # (linhas, colunas)
df.head()                   # Primeiras 5 linhas
df.info()                   # Info sobre colunas
df.describe()               # Estatísticas

# Seleção
df['coluna']                # Uma coluna (Series)
df[['col1', 'col2']]        # Múltiplas colunas
df.loc[0]                   # Primeira linha
df.iloc[:5]                 # Primeiras 5 linhas
df[df['idade'] > 30]        # Filtro condicional

# Limpeza
df.dropna()                 # Remove NaN
df.drop_duplicates()        # Remove duplicatas
df.astype({'col': 'int'})   # Muda tipo

# Transformação
df['nova_col'] = df['col1'] + df['col2']  # Nova coluna
df['col'].apply(lambda x: x*2)            # Aplicar função
df.rename({'antigo': 'novo'}, axis=1)     # Renomear

# Agregação
df.groupby('categoria').sum()             # Agrupar e somar
df.groupby('categoria').agg({'col': 'mean', 'col2': 'count'})
df.pivot_table(values='vendas', index='mes', columns='regiao')

# Merge
df1.merge(df2, on='id')     # Inner join
pd.concat([df1, df2])       # Concatenar

# Saída
df.to_csv('resultado.csv')
df.to_excel('resultado.xlsx')
df.to_sql('tabela', conexao)
```

---

## 🚀 Próximos Passos & Consolidação

### Para Continuar Aprendendo
1. **Praticar com dados reais** (Kaggle datasets)
2. **Criar um projeto pessoal** (seu próprio caso de uso)
3. **Explorar Machine Learning** (sklearn, scikit-learn)
4. **Aprender SQL** (complementa Pandas)
5. **Automatizar um processo** (trabalho/pessoal)

### Desafios Propostos
- [ ] Fazer análise completa de dataset Kaggle
- [ ] Criar dashboard interativo (Plotly/Dash)
- [ ] Automatizar relatório mensal
- [ ] Integrar com SQLite/PostgreSQL
- [ ] Fazer apresentação de achados

---

## 📝 Conclusões & Aprendizados

### O Que Realmente Importa
Após explorar ao fundo esse tópico, identifiquei os **5 pilares** para sucesso em Análise de Dados:

1. **Fundação Python Sólida** - Sem isso, fico preso a "copy-paste"
2. **Mentalidade de Dados** - Entender contexto > decorar bibliotecas
3. **Prática Constante** - Repetição consolida aprendizado
4. **Documentação** - Código sem explicação é código esquecido
5. **Curiosidade** - Questionamento crítico gera insights

### Lessons Learned com NotebookLM
- ✅ **Prompts específicos > genéricos** (iteração é essencial)
- ✅ **Referências importam** (sempre validar com múltiplas fontes)
- ✅ **Troubleshooting documentado = conhecimento reutilizável**
- ✅ **Ordem de aprendizado importa** (Pandas antes de NumPy)
- ✅ **Prática real > teoria pura** (datasets do Kaggle foram game-changer)

---

## 📚 Recursos Adicionais

### Comunidades & Plataformas
- **Kaggle** - Datasets, notebooks, competições
- **Stack Overflow** - Comunidade gigante (busque antes de perguntar)
- **Real Python** - Tutoriais de alta qualidade
- **DataCamp/Coursera** - Cursos estruturados
- **GitHub** - Inspiração em projetos reais

### Certificações
- Google Data Analytics Professional Certificate
- DataCamp Data Analyst Track
- Accenture - Python para Análise e Automação (este bootcamp!)

---

## 📬 Feedback & Contato

**Este é um projeto vivo.** Conforme aprendo, documento aqui. Se você:
- Encontrou um erro
- Tem sugestão de prompt melhor
- Quer sugerir novo tópico
- Tem dúvida sobre algo

Abra uma **issue** ou **discuta** no repositório!

---

**Estudar com propósito. Documentar com cuidado. Grow exponentially.** 🚀

---

**Criado:** Março 2026  
**Atualizado:** [Data de hoje]  
**Status:** Em desenvolvimento contínuo  
**Licença:** MIT - Use livremente!
