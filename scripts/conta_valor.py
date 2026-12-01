import pandas as pd
from pathlib import Path


# ============================================================
# CONFIGURAÇÃO
# ============================================================

PASTA = Path(
    r"C:\projetos\TCC\dados\unificadas"
)

# Coluna que será analisada
COLUNA_ANALISAR = "TP_REDE"

# Valor que será contado
VALOR_CONTAR = "1"

# Quantidade de linhas lidas por vez
TAMANHO_CHUNK = 100000


# ============================================================
# NORMALIZAR VALOR
# ============================================================

def normalizar_valor(valor):

    if pd.isna(valor):
        return ""

    return str(valor).strip()


valor_procurado = normalizar_valor(
    VALOR_CONTAR
)


# ============================================================
# PROCESSAR TODOS OS CSV
# ============================================================

arquivos = sorted(
    PASTA.glob("*.csv")
)


if not arquivos:

    print("Nenhum arquivo CSV encontrado.")
    exit()


for arquivo in arquivos:

    print("\n" + "=" * 70)
    print(f"ARQUIVO: {arquivo.name}")
    print("=" * 70)

    try:

        total_encontrado = 0
        total_linhas = 0
        coluna_encontrada = False


        # ----------------------------------------------------
        # LER O ARQUIVO EM CHUNKS
        # ----------------------------------------------------

        for chunk in pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str,
            usecols=lambda coluna:
                coluna.strip() == COLUNA_ANALISAR,
            chunksize=TAMANHO_CHUNK
        ):

            coluna_encontrada = True

            # Remover espaços dos nomes
            chunk.columns = (
                chunk.columns.str.strip()
            )

            serie = (
                chunk[COLUNA_ANALISAR]
                .fillna("")
                .astype(str)
                .str.strip()
            )

            # Contar ocorrências
            quantidade = (
                serie == valor_procurado
            ).sum()

            total_encontrado += int(
                quantidade
            )

            total_linhas += len(chunk)


        # ----------------------------------------------------
        # RESULTADO
        # ----------------------------------------------------

        if not coluna_encontrada:

            print(
                f"X A coluna '{COLUNA_ANALISAR}' "
                "não existe neste arquivo."
            )

        else:

            print(
                f"Coluna analisada: {COLUNA_ANALISAR}"
            )

            print(
                f"Valor procurado: {VALOR_CONTAR}"
            )

            print(
                f"Total de linhas: {total_linhas:,}"
            )

            print(
                f"Quantidade encontrada: "
                f"{total_encontrado:,}"
            )


    except Exception as erro:

        print(
            f"✗ Erro ao processar "
            f"{arquivo.name}: {erro}"
        )


print("\n" + "=" * 70)
print("CONTAGEM CONCLUÍDA")
print("=" * 70)