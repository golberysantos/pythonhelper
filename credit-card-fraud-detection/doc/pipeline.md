# Documentação Completa com Código-Fonte — Detecção de Fraude em Cartão de Crédito (`creditcard.csv`)

## 1. Visão Geral e Objetivo do Projeto
Este documento reúne todo o pipeline desenvolvido no Google Colab (`credit_card_fraud_detection.ipynb`) para identificar transações fraudulentas (`Class = 1`) em relação às normais (`Class = 0`) no dataset `creditcard.csv`, carregado diretamente por URL sem versionar o arquivo `.csv` no Git.

- **Notebook principal:** [`credit_card_fraud_detection.ipynb`](../credit_card_fraud_detection.ipynb)
- **Execução interativa no Colab:** [Abrir notebook no Google Colab](https://colab.research.google.com/drive/1fqhh0aE4gt3PppGsCC8iOwB7As2W4RC7)
- **Dataset:** 284.807 transações e 31 colunas originais (`Time`, `V1`–`V28`, `Amount` e `Class`).
- **Desbalanceamento:** ~284.315 transações normais (~99,83%) contra 492 fraudes (~0,17%).
- **Métricas principais:** `Precision`, `Recall` e `F1-score` da classe `1`, além de `ROC-AUC` e `PR-AUC`.

---

## 2. Ingestão, EDA, Transformação `log1p`, Split e Padronização

### 2.1 Resumo e Decisões
- **Qualidade:** 0 valores nulos e 1.081 linhas duplicadas identificadas na EDA e registradas como hipótese experimental.
- **Transformação:** criação de `Amount_log = np.log1p(Amount)` e remoção de `Amount` original da matriz `X` (mantendo 30 features).
- **Divisão e escala sem vazamento:** `train_test_split` estratificado (`test_size=0.2`, `stratify=y`, `random_state=42`) seguido de `StandardScaler` ajustado apenas em `X_train`.

### 2.2 Código-Fonte
```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 1. Carregamento direto via URL (evita salvar creditcard.csv no repositório)
url = "https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv"
df = pd.read_csv(url)

print("Shape:", df.shape)
print("Nulos totais:", int(df.isna().sum().sum()))
print("Duplicatas:", int(df.duplicated().sum()))
print("Distribuição de Class:\n", df["Class"].value_counts())
print("Proporção de fraude (%):", round(df["Class"].mean() * 100, 4))

# 2. Transformação log1p em Amount e remoção de Amount bruto de X
df["Amount_log"] = np.log1p(df["Amount"])
X = df.drop(columns=["Class", "Amount"])
y = df["Class"]

# 3. Divisão estratificada treino/teste (80/20)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42,
)

# 4. Padronização sem vazamento (fit apenas em X_train)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("X_train_scaled:", X_train_scaled.shape, "| Fraudes no treino:", int(y_train.sum()))
print("X_test_scaled :", X_test_scaled.shape, "| Fraudes no teste :", int(y_test.sum()))
```

---

## 3. Desafio 9 — Baseline com Regressão Logística

### 3.1 Resultados Obtidos (Classe 1)
- **Precision:** `0.8312` | **Recall:** `0.6531` | **F1-score:** `0.7314`
- **Matriz de confusão:** `TP = 64`, `FP = 13`, `FN = 34`, `TN = 56851`

### 3.2 Código-Fonte
```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix

modelo_lr = LogisticRegression(max_iter=1000, random_state=42)
modelo_lr.fit(X_train_scaled, y_train)

y_pred = modelo_lr.predict(X_test_scaled)

print("=== Classification Report (LogisticRegression) ===")
print(classification_report(y_test, y_pred, digits=4))

cm = confusion_matrix(y_test, y_pred)
tn, fp, fn, tp = cm.ravel()
print("=== Matriz de Confusão ===")
print(cm)
print(f"TP: {tp} | FP: {fp} | FN: {fn} | TN: {tn}")
```

---

## 4. Desafio 10 — Random Forest com `class_weight="balanced"`

### 4.1 Resultados Obtidos (Classe 1)
- **Precision:** `0.9605` | **Recall:** `0.7449` | **F1-score:** `0.8391`
- **Matriz de confusão:** `TP = 73`, `FP = 3`, `FN = 25`, `TN = 56861`
- **Comparação vs. Baseline:** o `Recall` subiu (`0.6531` -> `0.7449`) e os falsos positivos diminuíram (`13` -> `3`), elevando bastante a `Precision` (`0.8312` -> `0.9605`).

### 4.2 Código-Fonte
```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)

modelo_rf = RandomForestClassifier(
    class_weight="balanced",
    random_state=42,
    n_jobs=-1,
)
modelo_rf.fit(X_train_scaled, y_train)

y_pred_rf = modelo_rf.predict(X_test_scaled)

print("=== Classification Report (Random Forest) ===")
print(classification_report(y_test, y_pred_rf, digits=4))

tn_rf, fp_rf, fn_rf, tp_rf = confusion_matrix(y_test, y_pred_rf).ravel()
prec_rf = precision_score(y_test, y_pred_rf, pos_label=1, zero_division=0)
rec_rf = recall_score(y_test, y_pred_rf, pos_label=1, zero_division=0)
f1_rf = f1_score(y_test, y_pred_rf, pos_label=1, zero_division=0)

print(
    f"Classe 1 -> Precision: {prec_rf:.4f} | Recall: {rec_rf:.4f} | F1: {f1_rf:.4f} "
    f"| TP: {tp_rf} | FP: {fp_rf} | FN: {fn_rf} | TN: {tn_rf}"
)
```

---

## 5. Desafio 11 — XGBoost e Comparação dos 3 Modelos (ROC e PR)

### 5.1 Resultados Obtidos (Classe 1)
- **XGBoost (`scale_pos_weight`):** **Precision:** `0.8737` | **Recall:** `0.8469` | **F1-score:** `0.8601` | `TP = 83`, `FP = 12`, `FN = 15`, `TN = 56852`.
- **Destaques:** o XGBoost liderou `Recall` (`0.8469`) e `F1-score` (`0.8601`). Entre `ROC-AUC` e `PR-AUC`, o `ROC-AUC` tende a parecer alto e próximo entre modelos por causa do grande número de negativos (`TN + FP`), enquanto o `PR-AUC` destaca melhor o comportamento na classe minoritária de fraude.

### 5.2 Código-Fonte
> *Nota:* esta célula utiliza `modelo_lr` e `modelo_rf` treinados nas Seções 3 e 4.

```python
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import (
    auc,
    average_precision_score,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
    roc_curve,
)
from xgboost import XGBClassifier

neg, pos = (y_train == 0).sum(), (y_train == 1).sum()
scale_pos_weight = neg / pos

modelo_xgb = XGBClassifier(
    n_estimators=200,
    learning_rate=0.1,
    max_depth=6,
    scale_pos_weight=scale_pos_weight,
    eval_metric="logloss",
    random_state=42,
    n_jobs=-1,
)
modelo_xgb.fit(X_train_scaled, y_train)

# Requer modelo_lr (Seção 3) e modelo_rf (Seção 4) executados previamente
modelos = {
    "LogisticRegression": modelo_lr,
    "RandomForest (balanced)": modelo_rf,
    "XGBoost (scale_pos_weight)": modelo_xgb,
}

linhas_resumo = []
for nome, est in modelos.items():
    y_pred_m = est.predict(X_test_scaled)
    y_prob_m = est.predict_proba(X_test_scaled)[:, 1]
    tn, fp, fn, tp = confusion_matrix(y_test, y_pred_m).ravel()

    linhas_resumo.append({
        "Modelo": nome,
        "Precision_1": round(float(precision_score(y_test, y_pred_m, pos_label=1, zero_division=0)), 4),
        "Recall_1": round(float(recall_score(y_test, y_pred_m, pos_label=1, zero_division=0)), 4),
        "F1_1": round(float(f1_score(y_test, y_pred_m, pos_label=1, zero_division=0)), 4),
        "TP": int(tp),
        "FP": int(fp),
        "FN": int(fn),
        "TN": int(tn),
        "ROC_AUC": round(float(roc_auc_score(y_test, y_prob_m)), 4),
        "PR_AUC": round(float(average_precision_score(y_test, y_prob_m)), 4),
    })

df_comp = pd.DataFrame(linhas_resumo)
display(df_comp)

fig, axes = plt.subplots(1, 2, figsize=(14, 5.5))

for nome, est in modelos.items():
    y_prob_m = est.predict_proba(X_test_scaled)[:, 1]
    fpr, tpr, _ = roc_curve(y_test, y_prob_m)
    axes[0].plot(fpr, tpr, label=f"{nome} (AUC = {auc(fpr, tpr):.4f})")

    prec_c, rec_c, _ = precision_recall_curve(y_test, y_prob_m)
    axes[1].plot(rec_c, prec_c, label=f"{nome} (AP = {average_precision_score(y_test, y_prob_m):.4f})")

prevalencia = (y_test == 1).mean()
axes[0].plot([0, 1], [0, 1], linestyle="--", color="gray", label="Aleatório (0.50)")
axes[0].set_title("Curva ROC (Teste)")
axes[0].set_xlabel("False Positive Rate (FPR)")
axes[0].set_ylabel("True Positive Rate / Recall (TPR)")
axes[0].legend(loc="lower right")
axes[0].grid(True, alpha=0.3)

axes[1].axhline(prevalencia, linestyle="--", color="gray", label=f"Prevalência (~{prevalencia:.4f})")
axes[1].set_title("Curva Precision-Recall (Teste)")
axes[1].set_xlabel("Recall (Classe 1)")
axes[1].set_ylabel("Precision (Classe 1)")
axes[1].legend(loc="upper right")
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
```

---

## 6. Desafio 12 — `Pipeline` (`StandardScaler` + Modelo) e Limiar `0.5` vs. `0.3`

### 6.1 Resultados Obtidos e Análise do Trade-off
- **Limiar `0.5`:** `TP = 64`, `FP = 13`, `FN = 34`, `TN = 56851` | `Precision = 0.8312`, `Recall = 0.6531`, `F1 = 0.7314`.
- **Limiar `0.3`:** `TP = 68`, `FP = 22`, `FN = 30`, `TN = 56842` | `Precision = 0.7556`, `Recall = 0.6939`, `F1 = 0.7234`.
- Reduzir o limiar de `0.5` para `0.3` sobre `predict_proba` aumenta a sensibilidade para fraudes (reduzindo `FN` e elevando o `Recall`), ao custo de mais falsos positivos (`FP` maior e `Precision` menor).

### 6.2 Código-Fonte
```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score
from sklearn.pipeline import Pipeline

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000, random_state=42)),
])

pipe.fit(X_train, y_train)
y_prob = pipe.predict_proba(X_test)[:, 1]

for limiar in [0.5, 0.3]:
    y_pred_t = (y_prob >= limiar).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_test, y_pred_t).ravel()
    prec = precision_score(y_test, y_pred_t, pos_label=1, zero_division=0)
    rec = recall_score(y_test, y_pred_t, pos_label=1, zero_division=0)
    f1 = f1_score(y_test, y_pred_t, pos_label=1, zero_division=0)

    print(f"=== Limiar {limiar:.1f} ===")
    print(f"TP: {tp} | FP: {fp} | FN: {fn} | TN: {tn}")
    print(f"Classe 1 -> Precision: {prec:.4f} | Recall: {rec:.4f} | F1: {f1:.4f}\n")
```

---

## 7. Desafio 13 — `GridSearchCV` com `StratifiedKFold` Otimizando `recall`

### 7.1 Resultados Obtidos e Boas Práticas
- **Validação cruzada:** `best_params_ = {'model__C': 1.0, 'model__class_weight': 'balanced'}` com recall médio de `0.9087`.
- **Teste:** `Recall = 0.9184`, `Precision = 0.0603`, `F1 = 0.1131` (`TP = 90`, `FP = 1403`, `FN = 8`, `TN = 55461`).
- O uso de `Pipeline` dentro de `StratifiedKFold` evita vazamento de dados na padronização durante cada fold, enquanto `scoring="recall"` prioriza capturar fraudes mesmo ao custo de muitos falsos positivos.

### 7.2 Código-Fonte
```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

pipe_grid = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000, random_state=42)),
])

param_grid = {
    "model__C": [0.01, 0.1, 1.0, 10.0],
    "model__class_weight": [None, "balanced"],
}

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

grid_search = GridSearchCV(
    estimator=pipe_grid,
    param_grid=param_grid,
    scoring="recall",
    cv=cv,
    n_jobs=-1,
    refit=True,
)

grid_search.fit(X_train, y_train)

print("best_params_:", grid_search.best_params_)
print(f"Melhor recall médio na CV: {grid_search.best_score_:.4f}")

melhor_modelo = grid_search.best_estimator_
y_pred_grid = melhor_modelo.predict(X_test)

rec_grid = recall_score(y_test, y_pred_grid, pos_label=1, zero_division=0)
prec_grid = precision_score(y_test, y_pred_grid, pos_label=1, zero_division=0)
f1_grid = f1_score(y_test, y_pred_grid, pos_label=1, zero_division=0)
tn_g, fp_g, fn_g, tp_g = confusion_matrix(y_test, y_pred_grid).ravel()

print(
    f"Teste -> Precision: {prec_grid:.4f} | Recall: {rec_grid:.4f} | F1: {f1_grid:.4f} "
    f"| TP: {tp_g} | FP: {fp_g} | FN: {fn_g} | TN: {tn_g}"
)
```

---

## 8. Desafio 14 — Importância Global e Explicabilidade Local com SHAP

### 8.1 Resultados Obtidos na Execução
- **Top 5 importância nativa (XGBoost):** `V14` (`0.5739`), `V4` (`0.0608`), `V12` (`0.0457`), `V8` (`0.0263`), `V7` (`0.0184`).
- **Top 5 média de `|SHAP|` na amostra:** `V14` (`2.5727`), `V4` (`1.8559`), `V12` (`0.8986`), `V10` (`0.7431`), `V11` (`0.6560`).
- **Explicação local — transação posição `1109` (índice original `153835`):**
  - Valor base (`expected_value`): `-0.1059` | Soma SHAP: `+12.8036`.
  - **Empurraram para cima (`SHAP > 0`):** `V14` (`+4.8764`), `V10` (`+1.8929`), `V4` (`+1.8413`), `V11` (`+0.9937`), `V3` (`+0.8317`).
  - **Empurraram para baixo (`SHAP < 0`):** `V26` (`-0.3159`), `V20` (`-0.2774`), `V5` (`-0.2307`), `Amount_log` (`-0.2279`), `V25` (`-0.1796`).

### 8.2 Código-Fonte
```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap

nomes_features = list(X.columns)

df_imp = pd.DataFrame({
    "feature": nomes_features,
    "importancia_modelo": modelo_xgb.feature_importances_,
}).sort_values("importancia_modelo", ascending=False)

print("=== Top 5 variáveis pela importância nativa (XGBoost) ===")
display(df_imp.head(5))

X_test_df = pd.DataFrame(X_test_scaled, columns=nomes_features, index=X_test.index)
amostra_shap = X_test_df.sample(n=min(2000, len(X_test_df)), random_state=42)

explainer = shap.TreeExplainer(modelo_xgb)
shap_values = explainer.shap_values(amostra_shap)

if isinstance(shap_values, list):
    sv_fraude = shap_values[1]
    base_val = explainer.expected_value[1]
elif hasattr(shap_values, "ndim") and shap_values.ndim == 3:
    sv_fraude = shap_values[:, :, 1]
    base_val = explainer.expected_value[1] if np.ndim(explainer.expected_value) > 0 else explainer.expected_value
else:
    sv_fraude = shap_values
    base_val = explainer.expected_value[1] if np.ndim(explainer.expected_value) > 0 else explainer.expected_value

imp_shap = np.abs(sv_fraude).mean(axis=0)
df_shap_imp = pd.DataFrame({
    "feature": nomes_features,
    "mean_abs_shap": imp_shap,
}).sort_values("mean_abs_shap", ascending=False)

print("\n=== Top 5 variáveis por média de |SHAP| na amostra ===")
display(df_shap_imp.head(5))

plt.figure(figsize=(10, 5))
shap.summary_plot(sv_fraude, amostra_shap, plot_type="bar", max_display=10, show=False)
plt.title("Importância Global SHAP — XGBoost")
plt.tight_layout()
plt.show()

preds_amostra = modelo_xgb.predict(amostra_shap.values)
indices_fraude_pred = np.where(preds_amostra == 1)[0]

if len(indices_fraude_pred) == 0:
    y_amostra = y_test.loc[amostra_shap.index]
    indices_fraude_pred = np.where(y_amostra.values == 1)[0]

idx_local = int(indices_fraude_pred[0])
linha_shap = pd.Series(sv_fraude[idx_local], index=nomes_features).sort_values(ascending=False)

print(f"\n=== Explicação local — Transação posição {idx_local} (índice original {amostra_shap.index[idx_local]}) ===")
print(f"Valor base (expected_value): {float(base_val):.4f} | Soma SHAP: {sv_fraude[idx_local].sum():.4f}")

print("\nFeatures que EMPURRARAM o score para CIMA (SHAP > 0):")
display(linha_shap[linha_shap > 0].head(5))

print("\nFeatures que EMPURRARAM o score para BAIXO (SHAP < 0):")
display(linha_shap[linha_shap < 0].tail(5).sort_values())
```

---

## 9. Desafio 15 — `README.md` Consolidado e Envio Limpo no Git

### 9.1 Resumo Executivo
A visão executiva, tabela comparativa e links oficiais do projeto ficam mantidos no [`README.md`](../README.md) na raiz da pasta `credit-card-fraud-detection`, mantendo este arquivo (`docs/pipeline.md`) como referência técnica detalhada com todo o código-fonte.

### 9.2 Comandos Git para Garantir `.gitignore` e Envio Limpo
```bash
# Garante que arquivos CSV não entrem no repositório
echo "*.csv" >> .gitignore

# Confere arquivos alterados/não rastreados antes do commit
git status

# Adiciona o README, a documentação em docs/, o notebook e o .gitignore
git add README.md docs/pipeline.md .gitignore credit_card_fraud_detection.ipynb
git commit -m "docs: adiciona pipeline completo com código, métricas e explicabilidade SHAP"
git push
```