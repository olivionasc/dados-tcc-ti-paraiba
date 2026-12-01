import pandas as pd
from pathlib import Path
import tempfile
import os


# ============================================================
# CONFIGURAÇÃO
# ============================================================

PASTA = Path(
    r"C:\projetos\TCC\dados\sisu\colunas padronizadas"
)

TAMANHO_CHUNK = 100000


# ============================================================
# LOCALIZAR ARQUIVOS
# ============================================================

arquivos = sorted(
    PASTA.glob("*.csv")
)

# Evita usar um arquivo de saída, caso exista
arquivos = [
    arquivo
    for arquivo in arquivos
    if not arquivo.name.endswith("_ordenado.csv")
]


if not arquivos:

    print("Nenhum arquivo CSV encontrado.")
    exit()


# ============================================================
# DEFINIR O PRIMEIRO ARQUIVO COMO REFERÊNCIA
# ============================================================

arquivo_referencia = arquivos[0]

df_referencia = pd.read_csv(
    arquivo_referencia,
    sep=";",
    encoding="utf-8-sig",
    dtype=str,
    nrows=0
)

colunas_referencia = list(
    df_referencia.columns
)


print("=" * 70)
print("ARQUIVO DE REFERÊNCIA")
print("=" * 70)

print(arquivo_referencia.name)

print("\nOrdem das colunas:")

for i, coluna in enumerate(
    colunas_referencia,
    start=1
):
    print(f"{i}. {coluna}")


# ============================================================
# PROCESSAR OS ARQUIVOS
# ============================================================

for arquivo in arquivos:

    print("\n" + "=" * 70)
    print(f"ARQUIVO: {arquivo.name}")
    print("=" * 70)

    try:

        # ----------------------------------------------------
        # LER SOMENTE O CABEÇALHO
        # ----------------------------------------------------

        cabecalho = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str,
            nrows=0
        )

        colunas_arquivo = list(
            cabecalho.columns
        )


        # ----------------------------------------------------
        # VERIFICAR COLUNAS FALTANTES E EXTRAS
        # ----------------------------------------------------

        conjunto_referencia = set(
            colunas_referencia
        )

        conjunto_arquivo = set(
            colunas_arquivo
        )

        colunas_faltantes = (
            conjunto_referencia
            - conjunto_arquivo
        )

        colunas_extras = (
            conjunto_arquivo
            - conjunto_referencia
        )


        # ----------------------------------------------------
        # IMPOSSÍVEL PADRONIZAR ESTE ARQUIVO
        # ----------------------------------------------------

        if colunas_faltantes or colunas_extras:

            print(
                "\nX O arquivo possui colunas "
                "diferentes da referência."
            )

            if colunas_faltantes:

                print("\nColunas faltantes:")

                for coluna in sorted(
                    colunas_faltantes
                ):
                    print(f"  - {coluna}")


            if colunas_extras:

                print("\nColunas extras:")

                for coluna in sorted(
                    colunas_extras
                ):
                    print(f"  - {coluna}")


            print(
                "\nArquivo não será alterado."
            )

            continue


        # ----------------------------------------------------
        # VERIFICAR SE A ORDEM JÁ É IGUAL
        # ----------------------------------------------------

        if colunas_arquivo == colunas_referencia:

            print(
                "\n✓ As colunas já estão na "
                "ordem correta."
            )

            continue


        # ----------------------------------------------------
        # A ORDEM É DIFERENTE
        # ----------------------------------------------------

        print(
            "\n⚠ As colunas estão em ordem diferente."
        )

        print(
            "Reordenando..."
        )


        # ----------------------------------------------------
        # CRIAR ARQUIVO TEMPORÁRIO
        # ----------------------------------------------------

        fd, arquivo_temporario = tempfile.mkstemp(
            suffix=".tmp",
            dir=arquivo.parent
        )

        os.close(fd)


        primeiro_chunk = True
        total_linhas = 0


        # ----------------------------------------------------
        # LER EM BLOCOS
        # ----------------------------------------------------

        for chunk in pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str,
            chunksize=TAMANHO_CHUNK
        ):

            # Reorganizar as colunas
            chunk = chunk[
                colunas_referencia
            ]

            total_linhas += len(chunk)


            # ------------------------------------------------
            # PRIMEIRO BLOCO
            # ------------------------------------------------

            if primeiro_chunk:

                chunk.to_csv(
                    arquivo_temporario,
                    sep=";",
                    encoding="utf-8-sig",
                    index=False,
                    mode="w"
                )

                primeiro_chunk = False


            # ------------------------------------------------
            # DEMAIS BLOCOS
            # ------------------------------------------------

            else:

                chunk.to_csv(
                    arquivo_temporario,
                    sep=";",
                    encoding="utf-8-sig",
                    index=False,
                    mode="a",
                    header=False
                )


        # ----------------------------------------------------
        # SUBSTITUIR O ORIGINAL
        # ----------------------------------------------------

        os.replace(
            arquivo_temporario,
            arquivo
        )

        arquivo_temporario = None


        print(
            f"✓ Arquivo reordenado com sucesso."
        )

        print(
            f"Linhas processadas: "
            f"{total_linhas:,}"
        )


    except PermissionError:

        print(
            "\nX Permissão negada."
        )


    except Exception as erro:

        print(
            f"\nX Erro ao processar o arquivo:"
        )

        print(erro)

        # Remover temporário se algo deu errado
        if (
            "arquivo_temporario" in locals()
            and arquivo_temporario
            and os.path.exists(
                arquivo_temporario
            )
        ):

            try:
                os.remove(
                    arquivo_temporario
                )
            except:
                pass


# ============================================================
# FINAL
# ============================================================

print("\n" + "=" * 70)
print("PROCESSAMENTO CONCLUÍDO")
print("=" * 70)