# Dashboard de Correlação: Macroeconomia vs. Criptoativos

Este projeto utiliza **Python** e análise de dados para monitorar a correlação entre o mercado acionário americano (**S&P 500**) e o mercado de criptoativos (**Bitcoin**). O objetivo é fornecer uma visão técnica e automatizada de tendências utilizando indicadores avançados.

<img width="1155" height="773" alt="Captura de Tela 2026-01-17 às 18 34 31" src="https://github.com/user-attachments/assets/f63e62a8-bb70-415c-af11-8704cdef8a91" />

## Funcionalidades

- **Análise Multiativos:** Comparação em tempo real entre o índice ^GSPC (S&P 500) e o par BTC-USD.
- **Indicadores Técnicos:**
  - **Nuvem de Ichimoku (Ichimoku Cloud):** Identificação de suporte, resistência e direção da tendência.
  - **Médias Móveis Exponenciais (EMA 20):** Identificação de tendências de curto prazo.
- **Visualização Interativa:** Gráficos gerados com `Plotly` que permitem zoom, inspeção de valores (hover) e exportação para HTML.
- **Automatização:** Coleta de dados via API do Yahoo Finance (`yfinance`).

##  Tecnologias Utilizadas

- **Linguagem:** Python 3.x
- **Bibliotecas:**
  - `Pandas`: Manipulação e tratamento de dados.
  - `Pandas_TA`: Cálculos de análise técnica.
  - `Yfinance`: Integração com dados do mercado financeiro.
  - `Plotly`: Visualização de dados de alta performance.

##  Por que o Ichimoku Cloud?

A Nuvem de Ichimoku foi escolhida por ser um indicador "investigativo" completo. Diferente de indicadores isolados, ela oferece:
1. **Senkou Span A & B:** Projeção de zonas de suporte e resistência futuras.
2. **Kijun-sen & Tenkan-sen:** Cruzamentos que indicam momentos de entrada e saída.

##  Como Executar o Projeto

1. Certifique-se de ter o Python instalado.
2. Instale as dependências:
   ```bash
   pip install pandas yfinance plotly pandas_ta
