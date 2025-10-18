# 🎪 Kidzhouse Festival 2025 → 2026 - Análise Preditiva# 🎪 Kidzhouse Festival 2025 → 2026 - Análise Preditiva



> **Estudo de Caso**: Análise preditiva e estratégias de ativação para eventos familiares> **Estudo de Caso**: Análise preditiva e estratégias de ativação para eventos familiares



## 📋 Sobre o Projeto## 📋 Sobre o Projeto



Este projeto é um estudo pessoal que realiza uma análise completa dos dados do Kidzhouse Festival 2025 e gera predições e estratégias para a edição 2026, considerando a mudança sazonal de outubro para julho.Este projeto é um estudo pessoal que realiza uma análise completa dos dados do Kidzhouse Festival 2025 e gera predições e estratégias para a edição 2026, considerando a mudança sazonal de outubro para julho.



### 🎯 Objetivos### 🎯 Objetivos

- **Análise Exploratória**: Entender padrões de vendas, campanhas e comportamento do público

- **Modelo Preditivo**: Estimar potencial de vendas 2026 com ajustes sazonais- **Análise Exploratória**: Entender padrões de vendas, campanhas e comportamento do público

- **Segmentação**: Criar estratégias de clustering para diferentes públicos- **Modelo Preditivo**: Estimar potencial de vendas 2026 com ajustes sazonais

- **Insights Estratégicos**: Propor estratégias de ativação baseadas em dados- **Segmentação**: Criar estratégias de clustering para diferentes públicos

- **Visualizações**: Dashboards interativos e relatórios automatizados- **Insights Estratégicos**: Propor estratégias de ativação baseadas em dados



## 📊 Datasets Utilizados



1. **Vendas (Mailing)**: 2.413 registros de ingressos vendidos## 🏗️ Estrutura do Projeto## 📊 Datasets Utilizados

2. **Meta Ads**: 370 registros de campanhas publicitárias  

3. **Audiência Social**: Dados demográficos e geográficos segmentados



## 🏗️ Estrutura do Projeto```1. **Vendas (Mailing)**: 2.761 registros de ingressos vendidos



```📁 kidzhouse-festival-analysis/2. **Meta Ads**: 11.803 registros de campanhas publicitárias

📁 kidzhouse-festival-analysis/

├── 📁 src/kidzhouse_analysis/     # Módulos Python principais├── 📁 src/kidzhouse_analysis/     # Módulos Python principais3. **Audiência Social**: Dados demográficos e geográficos

│   ├── __init__.py

│   ├── data_loader.py             # Carregamento e limpeza de dados│   ├── __init__.py

│   ├── exploratory_analysis.py    # Análise exploratória

│   ├── predictive_model.py        # Modelos de machine learning│   ├── data_loader.py             # Carregamento e limpeza de dados## 🚀 Instalação e Uso

│   ├── segmentation.py            # Segmentação de clientes

│   └── visualizations.py          # Gráficos e dashboards│   ├── exploratory_analysis.py    # Análise exploratória

├── 📁 app/                        # Dashboard Streamlit

│   └── dashboard.py│   ├── predictive_model.py        # Modelos de machine learning### Pré-requisitos

├── 📁 notebooks/                  # Análise interativa Jupyter

│   └── kidzhouse_analysis.ipynb│   ├── segmentation.py            # Segmentação de clientes

├── 📁 data/                       # Datasets CSV originais

│   ├── Mailing - KidzHouse Festival 2025 - Mailing.csv│   └── visualizations.py          # Gráficos e dashboards- Python 3.9+

│   ├── Meta Ads - KidzHouse Festival 2025 - Meta Ads.csv

│   └── Social Audience - KidzHouse Festival 2025 - Público.csv├── 📁 app/                        # Dashboard Streamlit- [uv](https://github.com/astral-sh/uv) (instalador de pacotes ultrarrápido)

├── 📁 outputs/                    # Relatórios e visualizações geradas

│   ├── relatorio_final.md│   └── dashboard.py

│   ├── predictions_2026.html

│   ├── sales_dashboard.html├── 📁 notebooks/                  # Análise interativa Jupyter### Instalação

│   ├── ads_performance.html

│   └── audience_insights.html│   └── kidzhouse_analysis.ipynb

├── main.py                        # Script principal

├── pyproject.toml                 # Configuração e dependências├── 📁 data/                       # Datasets CSV originais```bash

└── README.md                      # Este arquivo

```│   ├── Mailing - KidzHouse Festival 2025 - Mailing.csv# Clone o repositório (se aplicável) ou navegue até a pasta



## 🚀 Como Executar│   ├── Meta Ads - KidzHouse Festival 2025 - Meta Ads.csvcd hopen



### Pré-requisitos│   └── Social Audience - KidzHouse Festival 2025 - Público.csv

- **Python 3.9+**

- **uv** (gerenciador de pacotes ultrarrápido)├── 📁 outputs/                    # Relatórios e visualizações geradas# Instale as dependências usando uv



### Instalação do uv (se necessário)│   ├── relatorio_final.mduv pip install -e .

```bash

# Windows│   ├── predictions_2026.html

powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

│   ├── sales_dashboard.html# Ou instale dependências de desenvolvimento

# macOS/Linux

curl -LsSf https://astral.sh/uv/install.sh | sh│   ├── ads_performance.htmluv pip install -e ".[dev]"

```

│   └── audience_insights.html```

### 1. Configuração do Ambiente

```bash├── main.py                        # Script principal

# Entre no diretório do projeto

cd kidzhouse-festival-analysis├── pyproject.toml                 # Configuração e dependências### Execução



# O uv automaticamente criará o ambiente virtual e instalará dependências└── README.md                      # Este arquivo

uv sync

``````#### 🔥 Método Rápido - Script Principal



### 2. Execução das Análises



#### 🎯 Pipeline Completo (Recomendado)## 🚀 Como Executar```bash

```bash

# Executa toda a análise: carregamento → análise → predições → relatórios# Execute a análise completa

uv run python main.py

```### Pré-requisitospython main.py



#### 📊 Dashboard Interativo- **Python 3.9+**```

```bash

# Inicia dashboard web no navegador- **uv** (gerenciador de pacotes ultrarrápido)

uv run streamlit run app/dashboard.py

```Este comando executa toda a pipeline de análise:

**Acesse**: `http://localhost:8501`

### Instalação do uv (se necessário)- ✅ Carregamento e limpeza de dados

#### 📓 Análise Interativa (Jupyter)

```bash```bash- ✅ Análise exploratória

# Inicia Jupyter Lab

uv run jupyter lab notebooks/# Windows- ✅ Treinamento de modelo preditivo

```

**Acesse**: `http://localhost:8888`powershell -c "irm https://astral.sh/uv/install.ps1 | iex"- ✅ Segmentação de clientes



## 📊 Funcionalidades Implementadas- ✅ Geração de visualizações



### 🔍 Análise Exploratória# macOS/Linux- ✅ Relatório final em Markdown

- ✅ **Análise de vendas**: padrões por dia, categoria, método de pagamento

- ✅ **Performance de campanhas**: ROI, CTR, alcance por tipo de campanhacurl -LsSf https://astral.sh/uv/install.sh | sh

- ✅ **Insights de audiência**: distribuição geográfica e demográfica

```#### 📊 Dashboard Interativo

### 🤖 Modelos Preditivos

- ✅ **Predição de receita 2026** com ajuste sazonal (outubro → julho)

- ✅ **Análise de elasticidade de preço**

- ✅ **Previsão de demanda mensal** com intervalos de confiança### 1. Configuração do Ambiente```bash



### 🎯 Segmentação e Estratégias```bash# Inicia dashboard Streamlit

- ✅ **Segmentação de clientes** (behavioural clustering)

- ✅ **Segmentação geográfica** (Tier 1, 2, 3)# Clone o repositório e entre no diretóriostreamlit run app/dashboard.py

- ✅ **Segmentação demográfica** (idade, gênero)

- ✅ **Estratégias de ativação** personalizadas por segmentocd kidzhouse-festival-analysis```



### 📈 Visualizações

- ✅ **Dashboards interativos** (Plotly)

- ✅ **Relatórios HTML** exportáveis# O uv automaticamente criará o ambiente virtual e instalará dependênciasInterface web interativa com:

- ✅ **Gráficos de predição** com cenários otimista/pessimista

uv sync- 📈 Visualizações dinâmicas

## 📋 Resultados Principais

```- 🎯 Filtros personalizáveis

### 💰 Projeções Financeiras 2026

- **Receita 2025**: R$ 80,00 (2.413 registros)- 🔮 Predições ajustáveis

- **Previsão 2026**: R$ 112,64 (ajuste sazonal -20%)

- **Fator sazonal**: 0.8 (mudança outubro → julho)### 2. Execução das Análises- 📋 Relatórios exportáveis



### 🎯 Segmentos Identificados

1. **Famílias Premium** (35%) - Combos e experiências VIP

2. **Pais Conscientes** (40%) - Solidário e educacional#### 🎯 Pipeline Completo (Recomendado)#### 📓 Notebook Jupyter

3. **Millennials Ativos** (25%) - Experiências digitais

```bash

### 🏙️ Oportunidades Geográficas

- **Tier 1** (São Paulo): 44,3% da audiência - otimizar conversão# Executa toda a análise: carregamento → análise → predições → relatórios```bash

- **Tier 2** (Grande SP): Alto potencial inexplorado

- **Tier 3** (Interior): Expansão futurauv run python main.py# Inicia Jupyter



## 📁 Outputs Gerados```jupyter lab notebooks/kidzhouse_analysis.ipynb



### Relatórios```

- `relatorio_final.md` - Relatório executivo completo

- `exploratory_report.txt` - Análise exploratória detalhada#### 📊 Dashboard Interativo



### Visualizações HTML```bashAnálise passo-a-passo com:

- `sales_dashboard.html` - Dashboard de vendas

- `predictions_2026.html` - Predições interativas# Inicia dashboard web no navegador- 🔍 Exploração interativa

- `ads_performance.html` - Performance de campanhas

- `audience_insights.html` - Insights de audiênciauv run streamlit run app/dashboard.py- 📊 Visualizações inline



### Dados Processados```- 🤖 Experimentos de modelo

- `predictions_2026.csv` - Predições detalhadas

- `customer_segments.csv` - Segmentação de clientes**Acesse**: `http://localhost:8501`- 💾 Exportação de resultados

- `geographic_segmentation.csv` - Análise geográfica



## 🛠️ Tecnologias Utilizadas

#### 📓 Análise Interativa (Jupyter)## 📁 Estrutura do Projeto

### Core

- **Python 3.9+** - Linguagem principal```bash

- **uv** - Gerenciador de pacotes e ambiente virtual

- **pandas** - Manipulação de dados# Inicia Jupyter Lab```

- **numpy** - Computação numérica

uv run jupyter lab notebooks/hopen/

### Machine Learning

- **scikit-learn** - Modelos preditivos e clustering```├── 📂 src/kidzhouse_analysis/    # Módulos principais

- **RandomForestRegressor** - Predição de receita

- **KMeans** - Segmentação de clientes**Acesse**: `http://localhost:8888`│   ├── __init__.py



### Visualização│   ├── data_loader.py           # Carregamento e limpeza

- **plotly** - Gráficos interativos

- **streamlit** - Dashboard web## 📊 Funcionalidades Implementadas│   ├── exploratory_analysis.py  # Análise exploratória

- **matplotlib/seaborn** - Gráficos estáticos

│   ├── predictive_model.py      # Modelos preditivos

### Análise

- **jupyter** - Notebooks interativos### 🔍 Análise Exploratória│   ├── segmentation.py          # Segmentação de clientes

- **scipy** - Análises estatísticas avançadas

- ✅ **Análise de vendas**: padrões por dia, categoria, método de pagamento│   └── visualizations.py        # Gráficos e dashboards

## 🔧 Comandos Úteis

- ✅ **Performance de campanhas**: ROI, CTR, alcance por tipo de campanha├── 📂 data/                     # Datasets CSV

```bash

# Instalar nova dependência- ✅ **Insights de audiência**: distribuição geográfica e demográfica│   ├── Mailing - KidzHouse Festival 2025 - Mailing.csv

uv add nome-do-pacote

│   ├── Meta Ads - KidzHouse Festival 2025 - Meta Ads.csv

# Atualizar dependências

uv sync --upgrade### 🤖 Modelos Preditivos│   └── Social Audience - KidzHouse Festival 2025 - Público.csv



# Executar testes (se implementados)- ✅ **Predição de receita 2026** com ajuste sazonal (outubro → julho)├── 📂 notebooks/                # Jupyter notebooks

uv run pytest

- ✅ **Análise de elasticidade de preço**│   └── kidzhouse_analysis.ipynb

# Gerar requirements.txt (se necessário)

uv export --format requirements-txt --output-file requirements.txt- ✅ **Previsão de demanda mensal** com intervalos de confiança├── 📂 app/                      # Dashboard Streamlit



# Limpar cache│   └── dashboard.py

uv cache clean

```### 🎯 Segmentação e Estratégias├── 📂 outputs/                  # Resultados gerados



## 📈 Próximos Passos- ✅ **Segmentação de clientes** (behavioural clustering)│   ├── *.html                   # Visualizações interativas



### Curto Prazo- ✅ **Segmentação geográfica** (Tier 1, 2, 3)│   ├── *.csv                    # Dados processados

- [ ] Implementar A/B tests para pricing

- [ ] Integração com APIs de marketing (Meta, Google)- ✅ **Segmentação demográfica** (idade, gênero)│   ├── *.txt                    # Relatórios

- [ ] Dashboard em tempo real

- ✅ **Estratégias de ativação** personalizadas por segmento│   └── sales_model.pkl          # Modelo treinado

### Médio Prazo

- [ ] Modelo de recomendação personalizada├── main.py                      # Script principal

- [ ] Análise de sentiment das redes sociais

- [ ] Automação de campanhas### 📈 Visualizações├── pyproject.toml              # Configuração do projeto



### Longo Prazo- ✅ **Dashboards interativos** (Plotly)└── README.md                   # Este arquivo

- [ ] Expansão para outros eventos

- [ ] Plataforma SaaS para festivais- ✅ **Relatórios HTML** exportáveis```

- [ ] IA generativa para criação de conteúdo

- ✅ **Gráficos de predição** com cenários otimista/pessimista

## 🎓 Aprendizados do Projeto

## 🎯 Principais Funcionalidades

### Data Science

- **ETL Pipeline**: Limpeza e estruturação de dados inconsistentes## 📋 Resultados Principais

- **Feature Engineering**: Criação de variáveis preditivas sazonais

- **Machine Learning**: RandomForest para previsão de receita### 🔍 Análise Exploratória

- **Clustering**: K-Means para segmentação comportamental

### 💰 Projeções Financeiras 2026- Padrões de vendas por dia, categoria e método de pagamento

### Visualização de Dados

- **Plotly**: Dashboards interativos e responsivos- **Receita 2025**: R$ 80,00 (2.413 registros)- Performance de campanhas Meta Ads

- **Streamlit**: Aplicações web para análise de dados

- **Storytelling**: Narrativa visual para insights de negócio- **Previsão 2026**: R$ 112,64 (ajuste sazonal -20%)- Insights demográficos e geográficos



### Estratégia de Negócios- **Fator sazonal**: 0.8 (mudança outubro → julho)- Correlações entre datasets

- **Análise Sazonal**: Impacto da mudança de época no evento

- **Segmentação**: Personalização de estratégias por público

- **Pricing**: Elasticidade e otimização de preços

- **Marketing Analytics**: ROI e performance de campanhas### 🎯 Segmentos Identificados### 🤖 Modelo Preditivo



## 📄 Licença1. **Famílias Premium** (35%) - Combos e experiências VIP- **Random Forest** para predição de vendas



Este projeto é um estudo pessoal desenvolvido para fins educacionais e de portfólio.2. **Pais Conscientes** (40%) - Solidário e educacional- Ajuste de **sazonalidade** (outubro → julho)



---3. **Millennials Ativos** (25%) - Experiências digitais- Análise de **elasticidade de preço**



**🎪 Transformando dados em insights, criando estratégias que fazem a diferença!**- Previsão de **demanda mensal**

### 🏙️ Oportunidades Geográficas

- **Tier 1** (São Paulo): 44,3% da audiência - otimizar conversão### 🎯 Segmentação

- **Tier 2** (Grande SP): Alto potencial inexplorado- **Clientes**: VIP Frequentes, Alto Valor, Jovens Exploradores...

- **Tier 3** (Interior): Expansão futura- **Geográfica**: Tier 1-4 por penetração de mercado

- **Demográfica**: Estratégias por faixa etária e gênero

## 📁 Outputs Gerados

### 📊 Visualizações

### Relatórios- Dashboards interativos com **Plotly**

- `relatorio_final.md` - Relatório executivo completo- Gráficos de vendas, campanhas e predições

- `exploratory_report.txt` - Análise exploratória detalhada- Interface **Streamlit** responsiva

- Exportação para HTML/PDF

### Visualizações HTML

- `sales_dashboard.html` - Dashboard de vendas## 📈 Principais Insights

- `predictions_2026.html` - Predições interativas

- `ads_performance.html` - Performance de campanhas### 💰 Financeiro

- `audience_insights.html` - Insights de audiência- **Receita 2025**: ~R$ 2.1M 

- **Ticket Médio**: ~R$ 150

### Dados Processados- **Predição 2026**: Redução ~20% por sazonalidade

- `predictions_2026.csv` - Predições detalhadas

- `customer_segments.csv` - Segmentação de clientes### 👥 Audiência

- `geographic_segmentation.csv` - Análise geográfica- **Concentração**: São Paulo (44.3%), Guarulhos (3.2%)

- **Demografia**: Mulheres 25-44 anos (73.5%)

## 🛠️ Tecnologias Utilizadas- **Pagamento**: PIX preferido (60%+)



### Core### 🚀 Estratégias 2026

- **Python 3.9+** - Linguagem principal1. **Expansão Geográfica**: Foco em cidades Tier 2

- **uv** - Gerenciador de pacotes e ambiente virtual2. **Família 360**: Atividades multi-geracionais

- **pandas** - Manipulação de dados3. **Digital-First**: App e gamificação

- **numpy** - Computação numérica4. **Férias de Julho**: Parcerias escolares



### Machine Learning## 🔮 Cenários 2026

- **scikit-learn** - Modelos preditivos e clustering

- **RandomForestRegressor** - Predição de receita| Cenário | Receita Estimada | Probabilidade |

- **KMeans** - Segmentação de clientes|---------|------------------|---------------|

| **Pessimista** | R$ 1.5M | 20% |

### Visualização| **Realista** | R$ 2.1M | 60% |

- **plotly** - Gráficos interativos| **Otimista** | R$ 2.7M | 20% |

- **streamlit** - Dashboard web

- **matplotlib/seaborn** - Gráficos estáticos## ⚙️ Configuração Avançada



### Análise### Dependências Opcionais

- **jupyter** - Notebooks interativos

- **scipy** - Análises estatísticas avançadas```bash

# Para desenvolvimento

## 🔧 Comandos Úteisuv pip install black flake8 pytest



```bash# Para visualizações avançadas  

# Instalar nova dependênciauv pip install plotly-dash

uv add nome-do-pacote

# Para exportação PDF

# Atualizar dependênciasuv pip install weasyprint

uv sync --upgrade```



# Executar testes (se implementados)### Configuração de Ambiente

uv run pytest

```bash

# Gerar requirements.txt (se necessário)# Variáveis de ambiente (opcional)

uv export --format requirements-txt --output-file requirements.txtexport KIDZHOUSE_DATA_DIR="./data"

export KIDZHOUSE_OUTPUT_DIR="./outputs"

# Limpar cache```

uv cache clean

```## 🤝 Desenvolvimento



## 📈 Próximos Passos### Executar Testes



### Curto Prazo (Q4 2025)```bash

- [ ] Implementar A/B tests para pricingpytest tests/ -v

- [ ] Integração com APIs de marketing (Meta, Google)```

- [ ] Dashboard em tempo real

### Formatação de Código

### Médio Prazo (Q1-Q2 2026)

- [ ] Modelo de recomendação personalizada```bash

- [ ] Análise de sentiment das redes sociaisblack src/ app/ main.py

- [ ] Automação de campanhasflake8 src/ app/ main.py

```

### Longo Prazo (2027+)

- [ ] Expansão para outros eventos### Contribuição

- [ ] Plataforma SaaS para festivais

- [ ] IA generativa para criação de conteúdo1. Fork o projeto

2. Crie uma branch (`git checkout -b feature/nova-feature`)

## 🤝 Contribuição3. Commit suas mudanças (`git commit -m 'Add: nova feature'`)

4. Push para a branch (`git push origin feature/nova-feature`)

Este projeto foi desenvolvido como solução para o **Desafio Técnico Hopen Data**. 5. Abra um Pull Request



### Desenvolvido por## 📄 Entregáveis

- **Análise de Dados**: Pipeline completo ETL e EDA

- **Machine Learning**: Modelos preditivos e clustering✅ **Script estruturado** (`main.py`) com documentação  

- **Visualização**: Dashboards interativos e relatórios✅ **Notebook Jupyter** (`notebooks/kidzhouse_analysis.ipynb`)  

- **Estratégia**: Segmentação e planos de ativação✅ **Relatório resumido** (`outputs/relatorio_final.md`)  

✅ **Dashboard interativo** (`app/dashboard.py`)  

## 📄 Licença✅ **Visualizações** (HTML em `outputs/`)  



Este projeto é propriedade intelectual desenvolvida para o desafio técnico Hopen Data.## 🏆 Tecnologias Utilizadas



---- **Python 3.9+**: Linguagem principal

- **pandas/numpy**: Manipulação de dados

**🎪 Transformando dados em estratégias vencedoras para o Kidzhouse Festival 2026!**- **scikit-learn**: Machine learning
- **plotly**: Visualizações interativas
- **streamlit**: Dashboard web
- **jupyter**: Notebooks interativos
- **uv**: Gerenciamento de dependências

## 📞 Contato

Projeto desenvolvido para o desafio técnico **Hopen Data** - Análise preditiva Kidzhouse Festival.

---

**🎪 Kidzhouse Festival 2026 - Dados que contam histórias, estratégias que geram resultados!**