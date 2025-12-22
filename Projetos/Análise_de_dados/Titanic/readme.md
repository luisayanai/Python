# 🚢 Análise Exploratória de Dados (EDA) - Titanic

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c?style=for-the-badge)

## 📄 Sobre o Projeto
Este projeto consiste em uma Análise Exploratória de Dados (EDA) do famoso dataset do **Titanic**. O objetivo principal foi aplicar conhecimentos de manipulação de dados com **Pandas** e visualização com **Matplotlib** para entender quais fatores influenciaram a sobrevivência dos passageiros.

O projeto simula um cenário real de análise de dados, indo desde a limpeza dos dados brutos até a geração de insights de negócio.

## 🎯 Objetivos da Análise
O script responde a perguntas chave, como:
- Qual a relação entre a **Classe Social** (1ª, 2ª, 3ª) e a chance de sobrevivência?
- A regra "Mulheres e crianças primeiro" foi realmente respeitada?
- Qual o impacto de viajar sozinho vs. viajar com a família?
- Qual a distribuição de idade entre os sobreviventes e os não-sobreviventes?

## 🛠️ Tecnologias Utilizadas
- **Python 3**
- **Pandas:** Para limpeza, tratamento de valores nulos (`fillna`), agrupamentos (`groupby`) e engenharia de atributos.
- **Matplotlib:** Para criação de gráficos de barras e histogramas.
- **Jupyter Notebook:** Ambiente de desenvolvimento.

## 📊 Principais Insights
Durante a análise, chegamos a algumas conclusões baseadas nos dados:

1.  **Gênero:** Mulheres tiveram uma taxa de sobrevivência significativamente maior que a dos homens (aprox. 74% vs 18%).
2.  **Classe Social:** Houve uma clara correlação entre dinheiro e sobrevivência. A 1ª classe teve as maiores taxas de sobrevivência, enquanto a 3ª classe teve as menores.
3.  **Tamanho da Família:** Descobrimos uma curva interessante. Pessoas viajando em pequenas famílias (2 a 4 membros) tiveram mais chances de sobreviver do que pessoas viajando sozinhas ou em famílias muito grandes (>5 membros).
4.  **Idade:** O histograma revelou que crianças pequenas (0-5 anos) foram salvas em grande número, enquanto jovens adultos (20-30 anos) representaram a maior parte das vítimas.

## 📂 Estrutura do Código
O notebook está organizado em três níveis de complexidade:
1.  **Nível 1 (Básico):** Inspeção inicial, contagem de valores e estatísticas descritivas.
2.  **Nível 2 (Intermediário):** Agrupamentos, tabelas dinâmicas e análise segmentada.
3.  **Nível 3 (Avançado):** Tratamento de dados faltantes (inputação da média na idade) e Feature Engineering (criação da coluna `FamilySize`).