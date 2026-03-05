import pandas as pd

def selic_acumulada(x):
    acumulado = ((x / 100 + 1).prod() - 1) * 100
    return round(100*acumulado,2)

def backtest(juros: pd.DataFrame, deposito: int):
    df = juros.copy()
    df['deposito'] = deposito

    # Coluna para armazenar saldo
    df['aportes'] = df['deposito'].cumsum()
    df["saldo_inicial"] = 0.0
    df["saldo_final"] = 0.0

    saldo = 0
    for i, row in df.iterrows():
        saldo += row["deposito"]
        df.at[i, "saldo_inicial"] = saldo
        rendimento = round(saldo * row["taxa"],2)
        df.at[i, "rendimento"] = rendimento
        df.at[i, "saldo_final"] = saldo + rendimento
        saldo = df.at[i,"saldo_final"]

    df['pct_aporte'] = df['aportes'] / df['saldo_final']
    df['rendimento_acumulado'] = df['rendimento'].cumsum()
    return df