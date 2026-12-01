import pandas as pd
from pathlib import Path


# CONFIGURAÇÃO
# ============================================================

PASTA = Path(r"C:\projetos\TCC\dados\sisu\colunas padronizadas")

COLUNA_ANALISAR = "SIGLA_IES"

# ============================================================

valores_unicos = set()


for arquivo in PASTA.glob("*.csv"):

    print(f"Lendo: {arquivo.name}")

    try:

        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str,
            usecols=[COLUNA_ANALISAR]
        )

        valores = (
            df[COLUNA_ANALISAR]
            .dropna()
            .str.strip()
        )

        valores_unicos.update(valores)

    except ValueError:
        print(
            f"⚠ Coluna '{COLUNA_ANALISAR}' não encontrada "
            f"em {arquivo.name}"
        )

    except Exception as erro:
        print(
            f"✗ Erro em {arquivo.name}: {erro}"
        )


valores_unicos = sorted(valores_unicos)

print("\n===================================")
print(f"VALORES ÚNICOS DE: {COLUNA_ANALISAR}")
print("===================================")

for valor in valores_unicos:
    print(valor)

print("\nTotal de valores diferentes:", len(valores_unicos))