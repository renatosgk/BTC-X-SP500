import yfinance as yf
import pandas as pd
import pandas_ta as ta
import plotly.graph_objects as go
from plotly.subplots import make_subplots

ativos = ['^GSPC', 'BTC-USD']
nomes = ['S&P 500 ', 'Bitcoin (USD)']

fig = make_subplots(rows=2, cols=1, 
                    shared_xaxes=True, 
                    vertical_spacing=0.1,
                    subplot_titles=nomes)

for i, ativo in enumerate(ativos):
    df = yf.download(ativo, period='1y', interval='1d')
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    ichimoku, span = ta.ichimoku(df['High'], df['Low'], df['Close'])
    
    df['EMA_20'] = ta.ema(df['Close'], length=20)
    
    # Adiciona os gráficos ao subplot
    fig.add_trace(go.Candlestick(x=df.index, open=df['Open'], high=df['High'], 
                                 low=df['Low'], close=df['Close'], name=f'Preço {ativo}'), 
                  row=i+1, col=1)

    fig.add_trace(go.Scatter(x=ichimoku.index, y=ichimoku['ISA_9'], 
                             line=dict(color='rgba(0, 255, 0, 0.3)', width=1), showlegend=False), 
                  row=i+1, col=1)
    
    fig.add_trace(go.Scatter(x=ichimoku.index, y=ichimoku['ISB_26'], 
                             line=dict(color='rgba(255, 0, 0, 0.3)', width=1),
                             fill='tonexty', fillcolor='rgba(150, 150, 150, 0.1)', 
                             name=f'Nuvem {ativo}'), 
                  row=i+1, col=1)

    fig.add_trace(go.Scatter(x=df.index, y=df['EMA_20'], line=dict(color='cyan', width=1.5), 
                             name=f'EMA 20 {ativo}'), 
                  row=i+1, col=1)

fig.update_layout(title='Análise Comparativa: S&P 500 vs Bitcoin ',
                  template='plotly_dark',
                  height=900,
                  xaxis2_rangeslider_visible=False,
                  xaxis_rangeslider_visible=False)

fig.show()