# AgroTempo Comunitário

Protótipo acadêmico de dashboard para explorar indicadores meteorológicos.

## ⚠️ Sobre os dados
`data/sample_synthetic_weather.csv` contém **dados sintéticos (artificiais)** gerados apenas para demonstrar ETL e interface. Não são medições meteorológicas reais de Joaçaba, não devem fundamentar conclusões acadêmicas sobre o clima nem decisões agrícolas.

Antes de apresentar resultados empíricos, substitua a amostra por dados públicos verificados, registre instituição, URL, período, data de acesso, licença/termos e resolução espacial; depois execute novamente limpeza, EDA e validação.

## Executar
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
# source .venv/bin/activate
pip install -r requirements.txt
python src/etl.py
streamlit run src/app.py
```

## Estrutura
- `data/`: amostra sintética demonstrativa
- `src/etl.py`: validação/limpeza básica
- `src/app.py`: dashboard Streamlit
- `notebooks/`: notebook de EDA
- `docs/`: documentação complementar

## Próximas etapas
1. Selecionar fonte meteorológica pública e confirmar cobertura.
2. Substituir dados sintéticos por dados reais com atribuição e termos adequados.
3. Criar EDA e relatório de qualidade com dados reais.
4. Validar requisitos e interface com usuários/parceiro comunitário.
5. Só adicionar modelo preditivo se a qualidade e o volume permitirem; comparar com baseline.
