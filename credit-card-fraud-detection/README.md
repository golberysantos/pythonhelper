# Detecção de Fraude em Cartão de Crédito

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
- **Importância global e SHAP:** registre aqui as variáveis no topo da importância global na sua rodada e o resumo da explicação local da fraude inspecionada (quais features tiveram impacto positivo `> 0` elevando o score de fraude e quais tiveram impacto negativo `< 0` puxando para a classe normal).

## 5. Mudanças em Relação à Expert
- Uso de `Amount_log` em substituição a `Amount` na matriz `X`.
- Registro explícito das 1.081 duplicatas na EDA para decisão consciente e experimentação.
- Encapsulamento em `Pipeline` com `StratifiedKFold` e `GridSearchCV` (`scoring="recall"`), análise de limiar (`0.3` vs. `0.5`) e explicabilidade global/local com SHAP, mantendo o `README.md` e o notebook reproduzíveis sem versionar `creditcard.csv`.