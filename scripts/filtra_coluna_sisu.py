import pandas as pd
import csv
from pathlib import Path
import os
import stat

# CONFIGURAÇÃO
# ============================================================

PASTA = Path(r"C:\projetos\TCC\dados\sisu\colunas padronizadas")

COLUNAS_PERMITIDAS = [
    "ANO",
    "EDICAO",
    "UF_IES",
    "SIGLA_IES",
    "NOME_CAMPUS",
    "CODIGO_CURSO",
    "NOME_CURSO",
    "TIPO_MOD_CONCORRENCIA",
    "MOD_CONCORRENCIA",
    "OPCAO",
    "APROVADO",
    "CLASSIFICACAO"
]

# ============================================================

def detectar_encoding(arquivo):

    encodings = [
        "utf-8-sig",
        "utf-8",
        "cp1252",
        "latin1"
    ]

    for encoding in encodings:

        try:
            with open(arquivo, "r", encoding=encoding) as f:
                f.read(10000)

            return encoding

        except UnicodeDecodeError:
            continue

    raise Exception(
        f"Não foi possível identificar a codificação de {arquivo.name}"
    )


def detectar_separador(arquivo, encoding):

    with open(
        arquivo,
        "r",
        encoding=encoding
    ) as f:

        amostra = f.read(10000)

    try:

        dialeto = csv.Sniffer().sniff(
            amostra,
            delimiters=[",", ";", "\t", "|"]
        )

        return dialeto.delimiter

    except csv.Error:

        return ","


for arquivo in PASTA.glob("*.csv"):

    print(f"\nProcessando: {arquivo.name}")

    try:

        encoding = detectar_encoding(arquivo)

        separador = detectar_separador(
            arquivo,
            encoding
        )

        print(f"Encoding: {encoding}")
        print(f"Separador: {repr(separador)}")


        df = pd.read_csv(
            arquivo,
            sep=separador,
            encoding=encoding,
            dtype=str,
            usecols=lambda coluna: coluna.strip() in COLUNAS_PERMITIDAS
        )

        df.columns = df.columns.str.strip()


        colunas_existentes = [
            coluna
            for coluna in COLUNAS_PERMITIDAS
            if coluna in df.columns
        ]

        df = df[colunas_existentes]

        try:

            os.chmod(
                arquivo,
                stat.S_IRUSR |
                stat.S_IWUSR |
                stat.S_IRGRP |
                stat.S_IWGRP |
                stat.S_IROTH |
                stat.S_IWOTH
            )

        except Exception:
            pass

        df.to_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            index=False
        )


        print("✓ Concluído.")


        colunas_faltantes = [
            coluna
            for coluna in COLUNAS_PERMITIDAS
            if coluna not in df.columns
        ]

        if colunas_faltantes:

            print("⚠ Colunas não encontradas nesse arquivo:")

            for coluna in colunas_faltantes:
                print(f"   - {coluna}")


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