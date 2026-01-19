# 🔍 XAI com SHAP: Explicabilidade em Modelos de Machine Learning

Este projeto foi desenvolvido para a disciplina de Inteligência Artificial com o objetivo de explorar técnicas de **IA Explicável (XAI)** utilizando o framework **SHAP (SHapley Additive exPlanations)**.

## 📌 Sobre o Projeto

O foco aqui é abrir a "caixa-preta" de modelos complexos. Utilizamos o conjunto de dados *California Housing* para prever preços de imóveis e, em seguida, aplicamos o SHAP para entender exatamente quais fatores (como renda da vizinhança ou localização) influenciaram cada previsão.

## 🧪 Como Funciona?

O projeto utiliza os **Valores de Shapley**, um conceito da Teoria dos Jogos, para distribuir de forma justa o impacto de cada variável no resultado final.

### Exemplo de Interpretação:

Abaixo, vemos um **Waterfall Plot** gerado pelo código. Ele mostra como uma casa que deveria custar em média **$207.200** teve seu preço reduzido para **$59.400** devido a fatores externos como a baixa renda da região (**MedInc**).

## 🛠️ Tecnologias Utilizadas

* **Python**
* **SHAP** (Biblioteca de explicabilidade)
* **XGBoost** (Modelo de regressão)
* **Scikit-learn**
* **Matplot**

## 📖 Referência

Este trabalho baseia-se no artigo:

> *Lundberg, Scott M., and Su-In Lee. "A unified approach to interpreting model predictions." Advances in neural information processing systems 30 (2017).*
