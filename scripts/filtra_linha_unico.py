import pandas as pd
from pathlib import Path

# CONFIGURAÇÃO
# ============================================================

PASTA = Path(r"D:\Users\Olívio\TCC\dados\csvs\backups\sisu - backup completo\sisu")

COLUNA_FILTRO = "UF_IES"

VALOR_FILTRO = "PB"


# ============================================================

for arquivo in PASTA.glob("*.csv"):

    print(f"\nProcessando: {arquivo.name}")

    try:

        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str
        )

        df.columns = df.columns.str.strip()

        if COLUNA_FILTRO not in df.columns:

            print(
                f"⚠ Coluna '{COLUNA_FILTRO}' não encontrada."
            )

            continue

        linhas_antes = len(df)

        df = df[
            df[COLUNA_FILTRO]
            .fillna("")
            .str.strip()
            .str.upper()
            == str(VALOR_FILTRO).strip().upper()
        ]

        linhas_depois = len(df)

        df.to_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            index=False
        )

        print(f"Linhas antes: {linhas_antes}")
        print(f"Linhas depois: {linhas_depois}")
        print(f"Linhas removidas: {linhas_antes - linhas_depois}")
        print(
            f"✓ Mantidas apenas as linhas onde "
            f"{COLUNA_FILTRO} = {VALOR_FILTRO}"
        )


    except PermissionError:

        print(
            f"✗ Permissão negada: {arquivo.name}"
        )


    except Exception as erro:

        print(
            f"✗ Erro em {arquivo.name}: {erro}"
        )


print("\n===================================")
print("PROCESSAMENTO CONCLUÍDO")
print("===================================")