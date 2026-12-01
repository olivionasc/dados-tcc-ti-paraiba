import pandas as pd
from pathlib import Path


# CONFIGURAÇÃO
# ============================================================

PASTA = Path(r"D:\Users\Olívio\TCC\dados\csvs\backups\sisu - backup completo\sisu")

COLUNA_FILTRO = "NOME_CURSO"

VALORES_FILTRO = [
    "ANÁLISE E DESENVOLVIMENTO DE SISTEMAS",
    "CIÊNCIA DA COMPUTAÇÃO",
    "CIÊNCIA DE DADOS E INTELIGÊNCIA ARTIFICIAL",
    "CIÊNCIA DE DADOS PARA NEGÓCIOS",
    "CIÊNCIAS DA COMPUTAÇÃO",
    "COMPUTAÇÃO",
    "ENGENHARIA DE COMPUTAÇÃO",
    "REDES DE COMPUTADORES",
    "SISTEMAS DE INFORMAÇÃO",
    "SISTEMAS DE TELECOMUNICAÇÕES",
    "SISTEMAS PARA INTERNET"
]


for arquivo in PASTA.glob("*.csv"):

    print(f"\nProcessando: {arquivo.name}")

    try:

        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str
        )

        # Remover espaços extras dos nomes das colunas
        df.columns = df.columns.str.strip()


        if COLUNA_FILTRO not in df.columns:

            print(
                f"⚠ Coluna '{COLUNA_FILTRO}' não encontrada."
            )

            continue


        linhas_antes = len(df)


        valores_normalizados = {
            str(valor).strip().upper()
            for valor in VALORES_FILTRO
        }


        df = df[
            df[COLUNA_FILTRO]
            .fillna("")
            .str.strip()
            .str.upper()
            .isin(valores_normalizados)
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
            f"✓ Mantidas apenas as linhas cujo valor de "
            f"'{COLUNA_FILTRO}' está na lista definida."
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