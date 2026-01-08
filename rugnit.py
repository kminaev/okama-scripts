import okama as ok
import numpy as np

import pandas as pd

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
plt.rcParams["figure.figsize"] = (12, 6)

def main():
    #ls = ['RUGBITR10Y.INDX', 'RUGBITR1Y.INDX']
    #ls = ['RUGBICP1Y.INDX', 'RUGBICP3Y.INDX']
    #ls = ['RUCBHYTR.INDX']
    ls = ['RUGBICP3Y.INDX']
    # assets = ok.search("RU000A107209")
    # print(assets)
    assets = ok.AssetList(ls)
    #assets[0].
    #assets.plot_assets()
    assets.get_rolling_cumulative_return(window=3).plot()
    plt.show()
    #print(assets)
    # moex = ok.AssetList(ls, ccy='RUB', first_date='2000-01', last_date='2024-12')
    # # moex
    # df_price = moex.annual_return_ts.loc[:, 'IMOEX.INDX']  # ценовая доходность, приведенная к году
    # # df_price.tail()
    # print(df_price.tail())
    # df = moex.assets_ror  # месячные данные доходности индексов IMOEX и MCFTR
    # print(df.tail())
    # df['div'] = df['MCFTR.INDX'] - df['IMOEX.INDX']
    # print(df.tail())
    # df_div = df['div'].resample('Y').apply(lambda x: np.prod(x + 1.) - 1)
    # print(df_div.tail(10) * 100)  # умножаем на 100 чтобы получить данные в процентах

    # infl_RUB = ok.Inflation('RUB.INFL')
    # annual_infl = infl_RUB.annual_inflation_ts['2015':'2024'] * 100
    # annual_infl.mean()

#     plot_dividend_yield('2015', '2024', 'Дивидендная и ценовая доходности Индекса Мосбиржи (2015 - 2024)',df_price, df_div, annual_infl)

# def plot_dividend_yield(first_year: str,
#                         last_year: str,
#                         title: str,
#                         df_price: pd.DataFrame,
#                         df_div: pd.DataFrame,
#                         infl: pd.Series):
#     bar_width = 300  # ширина столбца диаграммы
#     x_axis = df_price[str(first_year): str(last_year)].index.to_timestamp()

#     fig = plt.figure()
#     ax = fig.add_axes([0, 0, 1, 1])
#     # бары ценовой доходности
#     ax.bar(x_axis, df_price[first_year: last_year] * 100, width=bar_width, label='Ценовая доходность')
#     # бары дивидендной доходности
#     ax.bar(x_axis, df_div[first_year: last_year] * 100, width=bar_width, label='Дивидндная доходность')
#     # линия инфляции
#     ax.plot(x_axis, infl[str(first_year): str(last_year)].values, linestyle='dashed', color='black', label='Инфляция')
#     # ось Х в положении y=0
#     ax.axhline(y=0, linewidth=0.7, color='k', label='_nolegend_')

#     ax.margins(0.02)

#     # регулирования надписей оси Х
#     years = mdates.YearLocator()  # ежегодный формат
#     years_fmt = mdates.DateFormatter('%Y')
#     # назначение формата надписей
#     ax.xaxis.set_major_locator(years)
#     ax.xaxis.set_major_formatter(years_fmt)

#     # Титул графика и легенда
#     ax.legend()
#     ax.set_title(title)
#     ax.set_ylabel('Доходность, %')

#     plt.show()

if __name__ == "__main__":
    main()
