'''
XGBoost (eXtreme Gradient Boosting) é uma biblioteca
de aprendizado de máquina de código aberto que implementa
uma versão otimizada do algoritmo de gradient boosting, um método
de ensemble que combina múltiplos modelos fracos — geralmente árvores de decisão —
para formar um modelo preditivo forte.
'''

import shap
import xgboost
from sklearn.model_selection import train_test_split

# 1. Carregar dados (Preços de casas na Califórnia)
X, y = shap.datasets.california()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 2. Treinar um modelo (XGBoost - uma "caixa preta" comum)
model = xgboost.XGBRegressor().fit(X_train, y_train)

# 3. Aplicar o SHAP
# O "Explainer" é o detetive que vai analisar o modelo
explainer = shap.Explainer(model)
shap_values = explainer(X_test)

# 4. Visualizar a explicação para UMA única casa (a primeira do teste)
# Isso mostra exatamente por que aquela casa custa o que custa
shap.plots.waterfall(shap_values[0])