# Detecção de Fraude em Cartão de Crédito

## Arquivos e Referências
- Notebook principal: [credit_card_fraud_detection.ipynb](./credit_card_fraud_detection.ipynb)
- Execução interativa no Colab: [Abrir notebook no Google Colab](https://colab.research.google.com/drive/1fqhh0aE4gt3PppGsCC8iOwB7As2W4RC7)
- Dataset oficial (carregado em memória via `pandas`, sem commit no Git): [TensorFlow creditcard.csv](https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv)

## 1. Problema e Desbalanceamento
O objetivo é identificar transações fraudulentas (`Class = 1`) em relação às normais (`Class = 0`) a partir do dataset oficial `creditcard.csv` (284.807 transações, 31 colunas originais: `Time`, `V1`–`V28`, `Amount` e `Class`), carregado diretamente da URL no Google Colab sem salvar o CSV no repositório.
- **Desbalanceamento:** ~284.315 transações normais (~99,83%) contra 492 fraudes (~0,17%), tornando a acurácia isolada enganosa e exigindo foco em métricas da classe positiva (`Recall`, `Precision`, `F1-score` e `PR-AUC`).

## 2. Preparação dos Dados
- **Qualidade:** 0 valores nulos e 1.081 linhas duplicadas registradas na EDA (mantidas no baseline e tratadas como hipótese experimental).
- **Transformação e escala:** criação de `Amount_log = np.log1p(Amount)` para reduzir a cauda longa e lidar com valores `0.0`, removendo `Amount` original de `X`.
- **Divisão e padronização sem vazamento:** `train_test_split` estratificado (`stratify=y`, `test_size=0.2`, `random_state=42`) seguido de `StandardScaler` ajustado apenas em `X_train` (`fit_transform`) e aplicado em `X_test` (`transform`), também encapsulado em `Pipeline` e `StratifiedKFold` no `GridSearchCV`.

## 3. Comparação dos Modelos (Classe 1)

| Modelo | Precision (Classe 1) | Recall (Classe 1) | F1-score (Classe 1) | TP | FP | FN | TN |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| LogisticRegression | 0.8312 | 0.6531 | 0.7314 | 64 | 13 | 34 | 56851 |
| RandomForest (balanced) | 0.9605 | 0.7449 | 0.8391 | 73 | 3 | 25 | 56861 |
| XGBoost (scale_pos_weight) | 0.8737 | 0.8469 | 0.8601 | 83 | 12 | 15 | 56852 |

## 4. Limiar de Decisão e Explicabilidade (SHAP)
- **Limiar (`0.5` vs. `0.3`):** reduzir o limiar de `0.5` para `0.3` sobre `predict_proba` aumenta a sensibilidade para fraudes (reduzindo `FN` e elevando `Recall`), ao custo de mais falsos positivos (`FP` maior e `Precision` menor). A escolha final depende do custo de deixar fraudes passarem versus o atrito de alertas/revisões em compras legítimas.
- **Importância global e SHAP:** no XGBoost, o top 5 da importância nativa foi liderado por `V14` (`0.5739`), `V4` (`0.0608`), `V12` (`0.0457`), `V8` (`0.0263`) e `V7` (`0.0184`), enquanto a média de `|SHAP|` na amostra destacou `V14` (`2.5727`), `V4` (`1.8559`), `V12` (`0.8986`), `V10` (`0.7431`) e `V11` (`0.6560`).
- **Explicação local (transação posição 1109 / índice original `153835`):** partindo do valor base `expected_value = -0.1059` com soma SHAP de `+12.8036`, as variáveis que mais empurraram o score para cima (`SHAP > 0`) foram `V14` (`+4.8764`), `V10` (`+1.8929`), `V4` (`+1.8413`), `V11` (`+0.9937`) e `V3` (`+0.8317`), superando os impactos negativos (`SHAP < 0`) de `V26` (`-0.3159`), `V20` (`-0.2774`), `V5` (`-0.2307`), `Amount_log` (`-0.2279`) e `V25` (`-0.1796`).

## 5. Mudanças em Relação à Expert
- Uso de `Amount_log` em substituição a `Amount` na matriz `X`.
- Registro explícito das 1.081 duplicatas na EDA para decisão consciente e experimentação.
- Encapsulamento em `Pipeline` com `StratifiedKFold` e `GridSearchCV` (`scoring="recall"`), análise de limiar (`0.3` vs. `0.5`) e explicabilidade global/local com SHAP, mantendo o `README.md` e o notebook reproduzíveis sem versionar `creditcard.csv`.