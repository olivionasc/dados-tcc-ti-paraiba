import pandas as pd
from pathlib import Path
import tempfile
import os


# ============================================================
# CONFIGURAÇÃO
# ============================================================

PASTA = Path(
    r"C:\projetos\TCC\dados\sisu\colunas completas"
)

# Quantidade de linhas processadas por vez
TAMANHO_CHUNK = 100000


# ============================================================
# LOCALIZAR OS ARQUIVOS
# ============================================================

arquivos = sorted(
    PASTA.glob("*.csv")
)


if not arquivos:

    print("Nenhum arquivo CSV encontrado.")
    exit()


# ============================================================
# DESCOBRIR TODAS AS COLUNAS
# ============================================================

todas_as_colunas = []

conjunto_colunas = set()


print("=" * 70)
print("ANALISANDO A ESTRUTURA DOS ARQUIVOS")
print("=" * 70)


for arquivo in arquivos:

    try:

        cabecalho = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str,
            nrows=0
        )

        # Remover espaços dos nomes
        colunas = [
            coluna.strip()
            for coluna in cabecalho.columns
        ]

        # Adicionar somente colunas ainda não encontradas
        for coluna in colunas:

            if coluna not in conjunto_colunas:

                conjunto_colunas.add(coluna)
                todas_as_colunas.append(coluna)

        print(
            f"✓ {arquivo.name}: "
            f"{len(colunas)} colunas"
        )


    except Exception as erro:

        print(
            f"✗ Erro ao ler "
            f"{arquivo.name}: {erro}"
        )


# ============================================================
# MOSTRAR A ESTRUTURA FINAL
# ============================================================

print("\n" + "=" * 70)
print("ESTRUTURA PADRONIZADA")
print("=" * 70)

print(
    f"\nTotal de colunas que todos os arquivos terão: "
    f"{len(todas_as_colunas)}"
)

print("\nOrdem das colunas:")

for numero, coluna in enumerate(
    todas_as_colunas,
    start=1
):

    print(
        f"{numero}. {coluna}"
    )


# ============================================================
# PADRONIZAR CADA ARQUIVO
# ============================================================

print("\n" + "=" * 70)
print("PADRONIZANDO OS ARQUIVOS")
print("=" * 70)


for arquivo in arquivos:

    print(
        f"\nProcessando: {arquivo.name}"
    )

    arquivo_temporario = None

    try:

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
        # LER O ARQUIVO EM BLOCOS
        # ----------------------------------------------------

        for chunk in pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str,
            chunksize=TAMANHO_CHUNK
        ):

            # Limpar nomes das colunas
            chunk.columns = (
                chunk.columns
                .str.strip()
            )


            # ------------------------------------------------
            # PADRONIZAR AS COLUNAS
            # ------------------------------------------------

            # Colunas que não existiam no arquivo são
            # automaticamente criadas com NaN.
            chunk = chunk.reindex(
                columns=todas_as_colunas
            )


            total_linhas += len(chunk)


            # ------------------------------------------------
            # GRAVAR PRIMEIRO BLOCO
            # ------------------------------------------------

            if primeiro_chunk:

                chunk.to_csv(
                    arquivo_temporario,
                    sep=";",
                    encoding="utf-8-sig",
                    index=False,
                    na_rep=""
                )

                primeiro_chunk = False


            # ------------------------------------------------
            # GRAVAR DEMAIS BLOCOS
            # ------------------------------------------------

            else:

                chunk.to_csv(
                    arquivo_temporario,
                    sep=";",
                    encoding="utf-8-sig",
                    index=False,
                    header=False,
                    mode="a",
                    na_rep=""
                )


        # ----------------------------------------------------
        # SUBSTITUIR O ARQUIVO ORIGINAL
        # ----------------------------------------------------

        os.replace(
            arquivo_temporario,
            arquivo
        )

        arquivo_temporario = None


        print(
            f"✓ Arquivo padronizado."
        )

        print(
            f"  Linhas: {total_linhas:,}"
        )


    except PermissionError:

        print(
            f"✗ Permissão negada: "
            f"{arquivo.name}"
        )


    except Exception as erro:

        print(
            f"✗ Erro ao processar "
            f"{arquivo.name}: {erro}"
        )


    finally:

        # Remover temporário caso tenha ocorrido erro
        if (
            arquivo_temporario
            and os.path.exists(
                arquivo_temporario
            )
        ):

            try:

                os.remove(
                    arquivo_temporario
                )

            except Exception:
                pass


# ============================================================
# VERIFICAÇÃO FINAL
# ============================================================

print("\n" + "=" * 70)
print("VERIFICAÇÃO FINAL")
print("=" * 70)


for arquivo in arquivos:

    try:

        cabecalho = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str,
            nrows=0
        )

        colunas = list(
            cabecalho.columns
        )

        if colunas == todas_as_colunas:

            print(
                f"✓ {arquivo.name}: "
                f"estrutura correta"
            )

        else:

            print(
                f"✗ {arquivo.name}: "
                f"estrutura diferente"
            )


    except Exception as erro:

        print(
            f"✗ Erro ao verificar "
            f"{arquivo.name}: {erro}"
        )


print("\n" + "=" * 70)
print("PROCESSAMENTO CONCLUÍDO")
print("=" * 70)