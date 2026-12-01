import pandas as pd
from pathlib import Path

# CONFIGURAÇÃO
# ============================================================

PASTA = Path(r"D:\Users\Olívio\TCC\dados\csvs\sisu\colunas padronizadas")

# ============================================================

for arquivo in PASTA.glob("*.csv"):

    try:
        df = pd.read_csv(
            arquivo,
            sep=None,
            engine="python",
            nrows=0,
            encoding="utf-8-sig"
        )

        quantidade_colunas = len(df.columns)

        print(
            f"{arquivo.name}: {quantidade_colunas} colunas"
        )

    except Exception as erro:

        print(
            f"{arquivo.name}: ERRO - {erro}"
        )