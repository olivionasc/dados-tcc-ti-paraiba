import pandas as pd
from pathlib import Path

# CONFIGURAÇÃO
# ============================================================

PASTA = Path(r"D:\Users\Olívio\TCC\dados\csvs\sisu")

COLUNA_ANALISAR = "UF_IES"

# ============================================================

for arquivo in PASTA.glob("*.csv"):

    print(f"\nAnalisando: {arquivo.name}")

    try:

        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str
        )

        df.columns = df.columns.str.strip()

        if COLUNA_ANALISAR not in df.columns:
            print(
                f"⚠ Coluna '{COLUNA_ANALISAR}' não encontrada."
            )
            continue

        # Considera como vazio:
        # - valores NaN
        # - células vazias
        # - células contendo apenas espaços

        vazios = (
            df[COLUNA_ANALISAR].isna()
            |
            df[COLUNA_ANALISAR].str.strip().eq("")
        )

        quantidade_vazios = vazios.sum()

        if quantidade_vazios > 0:

            print(
                f"⚠ Existem {quantidade_vazios} "
                f"valores vazios na coluna "
                f"'{COLUNA_ANALISAR}'."
            )

            linhas = df.index[vazios] + 2

            print("Linhas com valor vazio:")
            print(", ".join(map(str, linhas)))

        else:

            print(
                f"✓ Nenhum valor vazio encontrado "
                f"na coluna '{COLUNA_ANALISAR}'."
            )


    except Exception as erro:

        print(f"✗ Erro ao ler o arquivo: {erro}")


print("\n===================================")
print("VERIFICAÇÃO CONCLUÍDA")
print("===================================")