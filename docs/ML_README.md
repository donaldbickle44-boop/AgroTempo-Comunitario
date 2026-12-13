# Baseline de Machine Learning — AgroTempo

## Objetivo
Demonstrar um fluxo de regressão que estima a temperatura do próximo registro diário a partir de atributos do registro atual.

## Limitação crítica
O CSV atual do projeto é sintético. O treinamento e as métricas geradas servem somente para testar código e integração. Não constituem validação científica, previsão meteorológica real ou recomendação agrícola.

## Treinar
Na raiz do repositório:
```bash
python -m pip install -r requirements.txt
python src/train_model.py
```
O script cria `models/temperatura_next_day.joblib` e `models/metrics.json`.

## Avaliação
A separação é temporal (primeiros 80% treino, últimos 20% teste), sem embaralhamento. Métricas reportadas: MAE, RMSE e R². Para avaliação real, comparar com baseline simples (persistência: temperatura de amanhã = temperatura de hoje), usar série histórica observada, documentar origem/licença/estação, tratar falhas e sazonalidade e validar em período futuro independente.

## Predição demonstrativa
```bash
python src/predict.py
```

## Próximas etapas antes de alegar uso comunitário
- Substituir amostra sintética por dados meteorológicos observados e documentar fonte.
- Evitar vazamento temporal e revisar a definição do alvo.
- Comparar com baseline de persistência e reportar resultados honestamente.
- Realizar teste de aceitação com usuários e guardar evidências consentidas.
- Não usar este modelo para decisões de plantio, irrigação ou proteção de culturas.
