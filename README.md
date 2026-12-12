# 🌦️ AgroTempo Comunitário

**Sistema de apoio ao planejamento agrícola por meio da análise de dados meteorológicos.**

Projeto acadêmico desenvolvido no contexto de Práticas Extensionistas IV, com foco na exploração e visualização de informações meteorológicas para apoiar o planejamento agrícola e promover o uso de dados na comunidade.

## 🎯 Objetivo

Desenvolver um protótipo de dashboard que permita visualizar indicadores meteorológicos, explorar séries temporais e demonstrar como a análise de dados pode contribuir para o planejamento agrícola.

## 🚀 Funcionalidades

- Dashboard interativo desenvolvido com Streamlit.
- Filtro de período para análise.
- Visualização de temperatura.
- Indicadores de precipitação.
- Indicadores de umidade.
- Gráficos de séries temporais.
- Distribuição de variáveis meteorológicas.
- Exportação dos dados exibidos.
- Rotina inicial de limpeza e preparação de dados.

## 🧰 Tecnologias

- Python
- Pandas
- NumPy
- Streamlit
- Plotly
- Jupyter Notebook

## 📁 Estrutura do projeto

```text
AgroTempo-Comunitario/
├── data/
│   └── sample_synthetic_weather.csv
├── docs/
│   └── NOTAS_DADOS.md
├── notebooks/
│   └── eda_inicial_sintetica.ipynb
├── src/
│   ├── app.py
│   └── etl.py
├── requirements.txt
└── README.md
```

## ⚙️ Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/donaldbickle44-boop/AgroTempo-Comunitario.git
```

### 2. Entrar na pasta

```bash
cd AgroTempo-Comunitario
```

### 3. Criar ambiente virtual

```bash
py -m venv .venv
```

### 4. Ativar ambiente virtual no Windows

```bash
.venv\Scripts\activate
```

### 5. Instalar dependências

```bash
py -m pip install -r requirements.txt
```

### 6. Executar aplicação

```bash
py -m streamlit run src/app.py
```

A aplicação será disponibilizada normalmente em:

http://localhost:8501

## ⚠️ Sobre os dados

O arquivo atualmente utilizado contém **dados sintéticos (artificiais)**, destinados exclusivamente à demonstração do processamento, dos indicadores e da interface.

Esses dados não representam medições meteorológicas reais de Joaçaba ou região e não devem fundamentar conclusões climáticas ou recomendações agrícolas reais.

A utilização futura de dados meteorológicos públicos requer identificação da fonte, período, cobertura, licença e validação da qualidade.

## 🔬 Etapas futuras

- Integrar dados meteorológicos públicos verificados.
- Ampliar a análise exploratória.
- Validar os indicadores e a interface.
- Realizar avaliação com usuários ou parceiros comunitários.
- Avaliar a viabilidade de funcionalidades preditivas após validação dos dados.

## 🎓 Contexto acadêmico

Projeto desenvolvido para fins acadêmicos, com foco em análise de dados, visualização de informações e aplicação prática de tecnologias de Ciência de Dados.

## 👨‍💻 Repositório

https://github.com/donaldbickle44-boop/AgroTempo-Comunitario
