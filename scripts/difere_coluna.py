import pandas as pd
from pathlib import Path

# CONFIGURAÇÃO
# ============================================================

PASTA = Path(r"C:\projetos\TCC\dados\sisu")

# ============================================================

colunas_ja_mostradas = set()

for arquivo in sorted(PASTA.glob("*.csv")):

    print("\n" + "=" * 60)
    print(f"ARQUIVO: {arquivo.name}")
    print("=" * 60)

    try:

        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            nrows=0
        )

        colunas = [
            coluna.strip()
            for coluna in df.columns
        ]


        colunas_novas = [
            coluna
            for coluna in colunas
            if coluna not in colunas_ja_mostradas
        ]


        if colunas_novas:

            for coluna in colunas_novas:
                print(f"- {coluna}")

        else:

            print("(Nenhuma coluna nova)")


        colunas_ja_mostradas.update(colunas)


    except Exception as erro:

        print(f"✗ Erro ao ler o arquivo: {erro}")


print("\n" + "=" * 60)
print("TOTAL DE COLUNAS DIFERENTES ENCONTRADAS:")
print(len(colunas_ja_mostradas))
print("=" * 60)