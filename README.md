# GERADOR DE GRAFOS

Sistema completo de geração e análise de grafos para estudos de redes complexas.

## Estrutura do Projeto

```
Gerador/
├── src/                           # Código fonte principal
│   ├── convencional/              # Gerador de grafos convencional
│   │   ├── gerador.py
│   │   ├── constants.py
│   │   ├── exceptions.py
│   │   ├── utils.py
│   │   ├── main.py
│   │   ├── test_convencional.py
│   │   └── visualizacao.py
│   ├── pwl/                       # Gerador de grafos power-law
│   │   ├── pwl.py
│   │   ├── constants.py
│   │   ├── main.py
│   │   ├── test_pwl.py
│   │   └── visualizacao.py
│   └── experimentos/              # Sistema de experimentos
│       ├── convencional.py        # Experimento convencional completo
│       ├── power_law.py           # Experimento power-law completo
│       ├── similaridade.py       # Métricas de equivalência estrutural
│       ├── paralelizacao.py      # Gerador de comandos para GNU parallel
│       ├── executar-tudo.py      # Executor geral (opcional)
│       └── README_experimentos.md
├── comandos_paralelos/            # Scripts de execução paralela
│   ├── comandos_todos.sh         # Comandos completos (mkdir + execução)
│   ├── comandos_todos_mkdir.sh   # Apenas criação de diretórios
│   ├── comandos_todos_python.sh   # Apenas execução Python
│   ├── concatenar_resultados.sh  # Script de concatenação de resultados
│   └── README.md
├── resultados/                    # Resultados dos experimentos
│   ├── exp_convencional/         # Resultados do experimento convencional
│   └── exp_powerlaw/             # Resultados do experimento power-law
├── requirements.txt
├── environment.yml
└── README.md
```

## Características Principais

### Geradores Implementados

**Gerador Convencional:**
- Grafos aleatórios com diferentes densidades
- Suporte a 6 tipos de grafos (Simples, Dirigido, Multigrafo, etc.)
- Configuração de componentes conexos
- Estratégias de densidade (Esparso, Denso, Sem preferência)
- Controle rigoroso sobre parâmetros especificados

**Gerador Power-Law:**
- Redes livre de escala com distribuição power-law
- Categorias de densidade (Denso, Moderado, Esparso)
- Validação da qualidade do ajuste power-law
- Teste Kolmogorov-Smirnov para verificação estatística

### Sistema de Experimentos

**Configuração Completa:**
- Modelo fatorial completo
- Múltiplas combinações de parâmetros
- Execução paralela otimizada para clusters
- Sistema de logs detalhados
- Concatenação automática de resultados

**Paralelização:**
- Estratégia baseada em seeds
- Independência total entre execuções
- Configurável via variável `MAIN_DIR` nos scripts

## Instalação e Configuração

### 1. Instalação das Dependências

**Opção A: Instalação Manual (Recomendada)**
```bash
pip install -r requirements.txt
```

**Opção B: Instalação Individual**
```bash
pip install numpy>=1.21.0 networkx>=2.8.0 pandas>=1.3.0
pip install scipy>=1.7.0 python-igraph>=0.10.0
pip install powerlaw>=1.5 matplotlib>=3.5.0 pytest>=6.0.0
```

### 2. Verificação da Instalação
```bash
# Teste do gerador convencional
python src/convencional/main.py

# Teste do gerador power-law
python src/pwl/main.py
```

## Uso Básico

### Gerador Convencional
```bash
# Execução interativa
python src/convencional/main.py
```

### Gerador Power-Law
```bash
# Execução interativa
python src/pwl/main.py
```

## Sistema de Experimentos

### Execução Individual
```bash
# Experimento convencional completo
python src/experimentos/convencional.py --seeds 1000 2000

# Experimento power-law completo
python src/experimentos/power_law.py --seeds 1000 2000

# Executar ambos os experimentos
python src/experimentos/executar-tudo.py --teste_rapido
```

### Execução Paralela

**1. Gerar comandos de execução:**
```bash
python src/experimentos/paralelizacao.py \
  --main_dir $(pwd) \
  --experimento todos \
  --seeds 2700001 3170702080 3548644859 1033592630 9263589860 \
         1883634842 7648101510 1502014705 7214842310 2606453957 \
         4194499680 2779365847 1094121244 1090525961 3310223418 \
         604827988 1549035388 795578792 182649370 1127200130 \
         332728275 1477598055 1157679575 3489403805 359655529 \
         3107219804 911079554 1642444692 3959116112 2991474091
```

**2. Configurar `MAIN_DIR` nos scripts gerados:**
Edite os arquivos em `comandos_paralelos/` e defina:
```bash
MAIN_DIR="/caminho/para/seu/projeto"
```

**3. Executar em paralelo (GNU parallel):**
```bash
cat comandos_paralelos/comandos_todos.sh | parallel -j 60
```

**4. Concatenação final:**
```bash
bash comandos_paralelos/concatenar_resultados.sh
```

## Tipos de Grafo Suportados

| Código | Tipo | Descrição |
|--------|------|-----------|
| 0 | Simples | Grafo não dirigido sem loops ou múltiplas arestas |
| 1 | Digrafo | Grafo dirigido sem loops ou múltiplas arestas |
| 20 | Multigrafo | Grafo não dirigido com múltiplas arestas |
| 21 | Multigrafo-Dirigido | Grafo dirigido com múltiplas arestas |
| 30 | Pseudografo | Grafo não dirigido com loops |
| 31 | Pseudografo-Dirigido | Grafo dirigido com loops |

## Métricas Coletadas

### Métricas Básicas
- **`num_vertices`**: Número de vértices
- **`num_arestas`**: Número de arestas
- **`densidade`**: Densidade do grafo (|E| / max_arestas)
- **`tipo_detectado`**: Tipo de grafo detectado após geração

### Métricas de Grau
- **`grau_medio`**: Grau médio dos vértices
- **`grau_mediana`**: Mediana dos graus
- **`grau_max`**: Grau máximo
- **`grau_min`**: Grau mínimo
- **`grau_desvio`**: Desvio padrão dos graus
- **`grau_skewness`**: Assimetria da distribuição de graus (apenas Power-Law)
- **`grau_kurtosis`**: Curtose da distribuição de graus (apenas Power-Law)

### Métricas de Conectividade
- **`num_componentes`**: Número de componentes conexas
- **`conectividade`**: Indicador binário de conectividade (1 = conexo, 0 = desconexo)
- **`num_componentes_fortes`**: Número de componentes fortemente conexas (apenas Convencional, grafos dirigidos)
- **`conectividade_forte`**: Indicador de conectividade forte (apenas Convencional, grafos dirigidos)

### Métricas de Centralidade

**PageRank:**
- **`pagerank_medio`**: PageRank médio
- **`pagerank_mediana`**: Mediana do PageRank
- **`pagerank_max`**: PageRank máximo
- **`pagerank_min`**: PageRank mínimo
- **`pagerank_desvio`**: Desvio padrão do PageRank

**Closeness Centrality:**
- **`closeness_medio`**: Closeness médio
- **`closeness_mediana`**: Mediana do Closeness
- **`closeness_max`**: Closeness máximo
- **`closeness_min`**: Closeness mínimo
- **`closeness_desvio`**: Desvio padrão do Closeness
- **`closeness_amostrado`**: Indicador se foi usado amostragem (apenas Convencional)

**Betweenness Centrality:**
- **`betweenness_medio`**: Betweenness médio
- **`betweenness_mediana`**: Mediana do Betweenness
- **`betweenness_max`**: Betweenness máximo
- **`betweenness_min`**: Betweenness mínimo
- **`betweenness_desvio`**: Desvio padrão do Betweenness

### Métricas de Distância
- **`diametro`**: Diâmetro do grafo (distância máxima entre dois vértices)
- **`raio`**: Raio do grafo (distância mínima do centro)
- **`distancia_media`**: Distância média entre todos os pares de vértices

*Nota: Para grafos desconexos ou muito grandes (>10.000 vértices), essas métricas podem ser `inf`.*

### Métricas de Comunidades

**Algoritmo Greedy Modularity:**
- **`num_comunidades_greedy`**: Número de comunidades detectadas
- **`modularidade_greedy`**: Modularidade do particionamento

**Algoritmo Label Propagation:**
- **`num_comunidades_label`**: Número de comunidades detectadas
- **`modularidade_label`**: Modularidade do particionamento

*Nota: Para grafos muito grandes (>100.000 vértices), essas métricas podem não ser calculadas.*

### Métricas Específicas do Gerador Convencional
- **`razao_vertices_arestas`**: Razão entre número de vértices e número de arestas

### Métricas Específicas do Gerador Power-Law
- **`qualidade_powerlaw_R`**: Coeficiente de correlação R do ajuste power-law
- **`qualidade_powerlaw_p_value`**: P-valor do teste Kolmogorov-Smirnov
- **`powerlaw_alpha`**: Expoente alpha da distribuição power-law
- **`powerlaw_xmin`**: Valor mínimo xmin para o ajuste power-law

### Métricas de Equivalência Estrutural (Entre Replicações)

**Estatísticas de Similaridade:**
- **`n_grafos`**: Número de grafos analisados
- **`n_pares`**: Número de pares de grafos comparados
- **`similaridade_media`**: Similaridade média entre todos os pares
- **`similaridade_mediana`**: Mediana das similaridades
- **`similaridade_desvio`**: Desvio padrão das similaridades
- **`similaridade_min`**: Similaridade mínima encontrada
- **`similaridade_max`**: Similaridade máxima encontrada
- **`similaridade_q25`**: Quartil 25 das similaridades
- **`similaridade_q75`**: Quartil 75 das similaridades

**Classificação de Pares:**
- **`pares_altamente_similares`**: Número de pares com similaridade > 0.8
- **`pares_medianamente_similares`**: Número de pares com similaridade entre 0.5 e 0.8
- **`pares_pouco_similares`**: Número de pares com similaridade ≤ 0.5
- **`fracao_altamente_similares`**: Fração de pares altamente similares
- **`fracao_medianamente_similares`**: Fração de pares medianamente similares
- **`fracao_pouco_similares`**: Fração de pares pouco similares

**Consistência:**
- **`consistencia_estrutural`**: Medida de consistência estrutural (igual à similaridade média)
- **`coeficiente_variacao`**: Coeficiente de variação (desvio/média)

**Detecção de Outliers:**
- **`n_outliers_estruturais`**: Número de grafos identificados como outliers estruturais
- **`indices_outliers`**: Lista de índices dos grafos outliers

### Métricas de Performance
- **`tempo_geracao_s`**: Tempo de geração de cada grafo (em segundos)
- **`tempo_geracao_medio_s`**: Tempo médio de geração (agregado por combinação)
- **`tempo_geracao_mediana_s`**: Tempo mediano de geração (agregado por combinação)

### Métricas de Controle
- **`taxa_sucesso`**: Taxa de sucesso na geração (grafos gerados / grafos solicitados)
- **`limite_atingido`**: Indicador se algum limite foi atingido durante a execução
- **`metricas_incompletas`**: Indicador se as métricas foram calculadas parcialmente (timeout)

### Parâmetros de Entrada (Incluídos nos Resultados)
- **`gerador`**: Nome do gerador ("Convencional" ou "Power-Law")
- **`tipo`**: Tipo de grafo solicitado
- **`numV`**: Número de vértices solicitado
- **`numA`**: Número de arestas solicitado (apenas Convencional)
- **`seed`**: Semente utilizada para geração
- **`estrategia_arestas`**: Estratégia de geração de arestas (apenas Convencional, ex: "Proporcional")
- **`preferencia_densidade`**: Preferência de densidade (0=Sem preferência, 1=Esparso, 2=Denso) - apenas Convencional
- **`numC`**: Número de componentes conexas (apenas Convencional)
- **`gamma`**: Expoente gamma da distribuição power-law (apenas Power-Law)
- **`num_grafos_gerados`**: Número de grafos efetivamente gerados para esta combinação

## Documentação Técnica

Para mais detalhes:
- **`src/experimentos/README_experimentos.md`** — Documentação completa dos experimentos
- **`comandos_paralelos/README.md`** — Guia de execução paralela

## Desenvolvimento

Sistema focado na análise comparativa de geradores de grafos e suas aplicações em redes complexas.

### Características Principais
- Sistema completo de experimentos com modelo fatorial
- Metodologia robusta para análise comparativa
- Paralelização otimizada para clusters
- Coleta abrangente de métricas estruturais e de performance
