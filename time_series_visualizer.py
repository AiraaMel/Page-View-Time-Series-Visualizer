import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

import numpy as np
if not hasattr(np, 'float'):
    np.float = float

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
# parse_dates=["date"]: converte a coluna date para o tipo datetime
# define a coluna date como índice da tabela
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=["date"], index_col="date")
df.head(3)
df.describe()
df.info()

# Clean data
# remover os extremos do df, que são considerados outliers
# calculo dos limites pelos percentis 2.5% e 97.5%
low = df['value'].quantile(0.025)
high = df['value'].quantile(0.975)

# filtra os que estão adequados, deixando de fora os outliers, no caso, resta 95% centrais
df = df[(df['value'] >= low) & (df['value'] <= high)]

def draw_line_plot():
   # cria uma nova figura com tamanho específico
    fig = plt.figure(figsize=(15, 5))
    
    # plota a série temporal, desenha a linha do gráfico, com a biblioteca matplotlib
    # tem dois eixos, x(horizontal) e y(vertical)
    # liga os pontos com uma linha
    # o df.index é uma lista de datas diarias, no caso o x do gráfico
    # o df['value'] é a coluna de visualizações diárias, eixo y
    # linewidth: espessura da linha
    plt.plot(df.index, df['value'], color="purple", linewidth=1)
    
    # título e rótulos
    plt.title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    plt.xlabel("Date")
    plt.ylabel("Page Views")
    
    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig


def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    # feita uma cópia do df para conseguir calcular as mémdias
    df_bar = df.copy()
    # define a divisão por mês e ano do df_bar, são acessados para extrair esses dados
    df_bar["year"] = df_bar.index.year
    df_bar["month"] = df_bar.index.month

    # nesse df são definidos grupos, assim, os dados são agrupados por ano e mês
    # ["value"].mean().: calcula a média de page views a partir da coluna value
    # unstack(): tranforma a tabela para ter anos nas linhas e meses na coluna, série com índice hirrárquico
    df_grouped = df_bar.groupby(["year", "month"])["value"].mean().unstack()

    # renome para aparecer nome do mês como no exemplo
    # criado o dicionário month_map
    month_map = {1: "January", 2: "February", 3: "March", 4: "April", 5: "May", 6: "June", 7: "July", 8: "August", 9: "September", 10: "October", 11: "November", 12: "December"}
    # método rename troca os nomes, pega colunas númericas e substitui pelos nomes equivalentes do dicionário
    # a mudança é feita direto no df_grouped
    # necessário pois quando o df_grouped foi definido as colunas estavam com os números do mês
    df_grouped.rename(columns=month_map, inplace=True)
    
    # Criar gráfico de barras
    fig = df_grouped.plot(kind="bar", figsize=(10, 6)).figure
    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months")
    
    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    # seaborn.boxplot(data=None, *, x=None, y=None, hue=None, order=None, hue_order=None, orient=None, 
    # color=None, palette=None, saturation=0.75, fill=True, dodge='auto', 
    # width=0.8, gap=0, whis=1.5, linecolor='auto', linewidth=None, fliersize=None, 
    # hue_norm=None, native_scale=False, log_scale=None, formatter=None, legend='auto', ax=None, **kwargs)

    # cria figura com os dois subplots lado a lado e defini tamanho
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    # Boxplot por ano (trend)
    # x='year: categoriza por ano
    # y='value': valor numérico que será distribuído
    # data=df_box: define o df que será usado
    # ax=axes[0]: indica o espaço onde o boxplot deve ser desenhado
    sns.boxplot( x='year', y='value', data=df_box, ax=axes[0],palette='pastel' )
    # define títulos
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')

    # Boxplot por mês (seasonality)
    # segue a mesma lógica do anterior, mas com order=month_order especifica a ordem
    sns.boxplot(x='month', y='value', data=df_box, order=month_order, ax=axes[1])
    # define titulos
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')

    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
