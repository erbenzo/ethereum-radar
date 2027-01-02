"""Recalcula las estadísticas escritas en la página a partir de Coin Metrics Community.

Uso: pip install pandas && python calculos/estadisticas.py [AAAA-MM-DD]
La fecha es el último día que se incluye (por defecto, 2026-12-31).
"""
import json
import sys
import urllib.request

import pandas as pd

FIN = sys.argv[1] if len(sys.argv) > 1 else "2026-12-31"
URL = ("https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=eth"
       "&metrics=PriceUSD,CapMVRVCur,FeeTotNtv&frequency=1d&start_time=2016-12-01"
       f"&end_time={FIN}&page_size=10000")


def bajar():
    filas, url = [], URL
    while url:
        with urllib.request.urlopen(url, timeout=60) as r:
            d = json.load(r)
        filas += d["data"]
        url = d.get("next_page_url")
    t = pd.DataFrame(filas)
    t.index = pd.to_datetime(t["time"].str[:10])
    return t[["PriceUSD", "CapMVRVCur", "FeeTotNtv"]].apply(pd.to_numeric).sort_index()


def modelo_6(d):
    """Días con el precio por debajo del realizado (MVRV < 1) y rendimiento a 365 días."""
    mvrv = d["CapMVRVCur"]["2017":]
    debajo = mvrv < 1
    un_anio = (d["PriceUSD"].shift(-365) / d["PriceUSD"] - 1)["2017":]
    hay = un_anio.notna()
    dias = pd.Series(mvrv.index[debajo])
    grupo = (dias.diff().dt.days > 90).cumsum()
    print("\nMODELO 6, precio realizado")
    print(f"  días por debajo: {debajo.mean():.1%}")
    print(f"  mediana a un año, por debajo: {un_anio[debajo & hay].median():.0%}; todos los días: {un_anio[hay].median():.0%}")
    print(f"  más abajo un año después: {(un_anio[debajo & hay] < 0).mean():.0%}")
    print(f"  mínimo: {mvrv.min():.2f} veces, el {mvrv.idxmin().date()}")
    for _, g in dias.groupby(grupo):
        print(f"  episodio: {g.iloc[0].date()} a {g.iloc[-1].date()}, {len(g)} días")


def inercia(d):
    """Rendimiento de la semana siguiente a una suba y a una baja, para los siete días de corte."""
    print("\nINERCIA SEMANAL (corte: tras suba, tras baja; autocorrelación hasta 2021 y desde 2022)")
    for corte in ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]:
        s = d["PriceUSD"]["2016-12-20":].resample("W-" + corte).last().pct_change().dropna()
        sig = s.shift(-1)
        nueva = s["2022":]
        print(f"  {corte}: {sig[s > 0].mean():.1%}, {sig[s < 0].mean():.1%}; {s[:'2021'].autocorr():.2f}, {nueva.autocorr():.2f};"
              f" desde 2022: {sig['2022':][nueva > 0].mean():.1%}, {sig['2022':][nueva < 0].mean():.1%}")


def dias_extremos(d):
    """Multiplicador desde enero de 2017 con y sin los diez mejores y peores días."""
    r = (d["PriceUSD"] / d["PriceUSD"].shift(1))["2017":].dropna().sort_values()
    total, peores, mejores = r.prod(), r.iloc[:10].prod(), r.iloc[-10:].prod()
    print("\nDÍAS EXTREMOS, multiplicador desde 2017")
    print(f"  total {total:.0f}; sin mejores {total / mejores:.0f}; sin peores {total / peores:.0f}; sin ambos {total / mejores / peores:.0f}")


def comisiones(d):
    """Mediana y promedio de las comisiones diarias: la diferencia delata los picos."""
    f = d["FeeTotNtv"]
    print("\nCOMISIONES DIARIAS, ETH")
    print(f"  últimos 30 días: mediana {f.iloc[-30:].median():.0f}, promedio {f.iloc[-30:].mean():.0f}")
    t = f["2021":].resample("QE").median()
    print("  medianas trimestrales:", ", ".join(f"{i:%Y-%m} {v:.0f}" for i, v in t.items()))


if __name__ == "__main__":
    datos = bajar()
    print(f"{len(datos)} días, hasta {datos.index[-1].date()}")
    p = datos["PriceUSD"]
    print(f"Variación del último año: {p.iloc[-1] / p.iloc[-366] - 1:.1%}")
    for f in (modelo_6, inercia, dias_extremos, comisiones):
        f(datos)
