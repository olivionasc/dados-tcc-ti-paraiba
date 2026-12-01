import pandas as pd
from pathlib import Path
import csv

# CONFIGURAÇÃO
# ============================================================

PASTA = Path(
    r"D:\Users\Olívio\TCC\dados\csvs\sisu"
)

# Quantidade de linhas processadas por vez
TAMANHO_CHUNK = 100000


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

            with open(
                arquivo,
                "r",
                encoding=encoding
            ) as f:

                f.read(10000)

            return encoding

        except UnicodeDecodeError:
            continue

    raise Exception(
        f"Não foi possível identificar a codificação de "
        f"{arquivo.name}"
    )


def detectar_separador(arquivo, encoding):

    with open(
        arquivo,
        "r",
        encoding=encoding,
        newline=""
    ) as f:

        amostra = f.read(50000)

    try:

        dialeto = csv.Sniffer().sniff(
            amostra,
            delimiters=[
                ";",
                ",",
                "\t",
                "|",
                ":"
            ]
        )

        return dialeto.delimiter

    except csv.Error:

        raise Exception(
            f"Não foi possível identificar o separador "
            f"de {arquivo.name}"
        )


arquivos = sorted(
    PASTA.glob("*.csv")
)


if not arquivos:

    print("Nenhum arquivo CSV encontrado.")
    exit()


for arquivo in arquivos:

    # Não processar novamente arquivos já convertidos
    if arquivo.stem.endswith("_virgula"):
        continue

    print("\n" + "=" * 70)
    print(f"ARQUIVO: {arquivo.name}")
    print("=" * 70)

    try:

        encoding = detectar_encoding(
            arquivo
        )

        separador_original = detectar_separador(
            arquivo,
            encoding
        )

        print(
            f"Separador original: "
            f"{repr(separador_original)}"
        )

        print(
            f"Codificação original: "
            f"{encoding}"
        )


        arquivo_saida = (
            arquivo.parent
            / f"{arquivo.stem}_virgula.csv"
        )


        primeiro_chunk = True
        total_linhas = 0

        for chunk in pd.read_csv(
            arquivo,
            sep=separador_original,
            encoding=encoding,
            dtype=str,
            chunksize=TAMANHO_CHUNK
        ):

            chunk.columns = (
                chunk.columns.str.strip()
            )

            total_linhas += len(chunk)


            if primeiro_chunk:

                chunk.to_csv(
                    arquivo_saida,
                    sep=",",
                    encoding="utf-8-sig",
                    index=False,
                    quoting=csv.QUOTE_MINIMAL,
                    doublequote=True,
                    mode="w"
                )

                primeiro_chunk = False


            else:

                chunk.to_csv(
                    arquivo_saida,
                    sep=",",
                    encoding="utf-8-sig",
                    index=False,
                    quoting=csv.QUOTE_MINIMAL,
                    doublequote=True,
                    mode="a",
                    header=False
                )


        print(
            f"Linhas processadas: "
            f"{total_linhas:,}"
        )

        print(
            f"Novo arquivo: "
            f"{arquivo_saida.name}"
        )

        print(
            "✓ Conversão concluída."
        )


    except Exception as erro:

        print(
            f"✗ Erro ao processar "
            f"{arquivo.name}:"
        )

        print(
            erro
        )


print("\n" + "=" * 70)
print("PROCESSAMENTO CONCLUÍDO")
print("=" * 70)