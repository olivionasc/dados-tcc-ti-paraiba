import pandas as pd
from pathlib import Path

# CONFIGURAÇÃO
# ============================================================

PASTA = Path(r"C:\projetos\TCC\dados\sisu\colunas padronizadas")

# Nome do arquivo que será criado
NOME_ARQUIVO_SAIDA = "BASE_INEP.csv"

# Quantidade de linhas lidas por vez durante a análise e unificação
TAMANHO_CHUNK = 100000


# ============================================================

arquivos = sorted(
    arquivo
    for arquivo in PASTA.glob("*.csv")
    if arquivo.name != NOME_ARQUIVO_SAIDA
)


if not arquivos:

    print("Nenhum arquivo CSV encontrado na pasta.")
    input("\nPressione ENTER para sair...")
    exit()


print("=" * 70)
print("ARQUIVOS ENCONTRADOS")
print("=" * 70)

for arquivo in arquivos:
    print(f"- {arquivo.name}")

print(f"\nTotal de arquivos: {len(arquivos)}")


informacoes = {}

colunas_referencia = None
nome_arquivo_referencia = None

existe_incompatibilidade = False


print("\n" + "=" * 70)
print("VERIFICAÇÃO DOS ARQUIVOS")
print("=" * 70)


for arquivo in arquivos:

    print(f"\n{'-' * 70}")
    print(f"Arquivo: {arquivo.name}")
    print(f"{'-' * 70}")

    try:

        cabecalho = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str,
            nrows=0
        )

        cabecalho.columns = cabecalho.columns.str.strip()

        colunas = list(cabecalho.columns)

        print(f"Quantidade de colunas: {len(colunas)}")


        colunas_duplicadas = [
            coluna
            for coluna in set(colunas)
            if colunas.count(coluna) > 1
        ]

        if colunas_duplicadas:

            print("\n⚠ COLUNAS DUPLICADAS:")
            for coluna in sorted(colunas_duplicadas):
                print(f"  - {coluna}")

            existe_incompatibilidade = True


        if colunas_referencia is None:

            colunas_referencia = colunas
            nome_arquivo_referencia = arquivo.name

            print("Este arquivo será usado como referência.")


        else:

            conjunto_referencia = set(colunas_referencia)
            conjunto_atual = set(colunas)


            faltando = conjunto_referencia - conjunto_atual

            if faltando:

                existe_incompatibilidade = True

                print("\n✗ COLUNAS FALTANDO:")

                for coluna in sorted(faltando):
                    print(f"  - {coluna}")


            extras = conjunto_atual - conjunto_referencia

            if extras:

                existe_incompatibilidade = True

                print("\n✗ COLUNAS EXTRAS:")

                for coluna in sorted(extras):
                    print(f"  - {coluna}")


            if (
                conjunto_referencia == conjunto_atual
                and colunas != colunas_referencia
            ):

                print(
                    "\n⚠ As colunas são as mesmas, "
                    "mas estão em ordem diferente."
                )

                print(
                    "A ordem será ajustada durante a unificação."
                )


        vazios_por_coluna = {}
        total_linhas = 0

        for chunk in pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str,
            chunksize=TAMANHO_CHUNK
        ):

            chunk.columns = chunk.columns.str.strip()

            total_linhas += len(chunk)

            for coluna in chunk.columns:

                vazios = (
                    chunk[coluna].isna()
                    |
                    chunk[coluna].fillna("").str.strip().eq("")
                )

                quantidade = vazios.sum()

                if quantidade > 0:

                    vazios_por_coluna[coluna] = (
                        vazios_por_coluna.get(coluna, 0)
                        + quantidade
                    )


        print(f"\nQuantidade de linhas: {total_linhas}")

        if vazios_por_coluna:

            print("\n⚠ VALORES VAZIOS ENCONTRADOS:")

            for coluna, quantidade in sorted(
                vazios_por_coluna.items()
            ):

                print(
                    f"  - {coluna}: {quantidade}"
                )

        else:

            print("\n✓ Nenhum valor vazio encontrado.")

        informacoes[arquivo.name] = {
            "colunas": colunas,
            "linhas": total_linhas,
            "vazios": vazios_por_coluna
        }


    except Exception as erro:

        print(
            f"\n✗ ERRO AO ANALISAR O ARQUIVO: {erro}"
        )

        existe_incompatibilidade = True


print("\n\n" + "=" * 70)
print("RESUMO DA VERIFICAÇÃO")
print("=" * 70)

print(
    f"\nArquivo de referência: {nome_arquivo_referencia}"
)

print(
    f"Quantidade de arquivos: {len(arquivos)}"
)

print(
    f"Quantidade de colunas esperadas: "
    f"{len(colunas_referencia)}"
)


if existe_incompatibilidade:

    print(
        "\n✗ FORAM ENCONTRADAS INCOMPATIBILIDADES "
        "ENTRE OS ARQUIVOS."
    )

    print(
        "\nA unificação NÃO será permitida "
        "para evitar colunas faltantes ou incompatíveis."
    )

    print(
        "\nCorrija as estruturas dos arquivos e execute "
        "o programa novamente."
    )

    input("\nPressione ENTER para sair...")
    exit()


print(
    "\n✓ Todos os arquivos possuem as mesmas colunas."
)

print(
    "✓ Nenhuma incompatibilidade estrutural foi encontrada."
)


print("\n" + "=" * 70)

while True:

    resposta = input(
        "Deseja unificar os arquivos? (s/n): "
    ).strip().lower()

    if resposta in ("s", "n"):
        break

    print(
        "Resposta inválida. Digite apenas 's' ou 'n'."
    )


if resposta == "n":

    print(
        "\nOperação cancelada."
    )

    print(
        "Nenhum arquivo foi unificado ou alterado."
    )

    input("\nPressione ENTER para sair...")
    exit()


print("\n" + "=" * 70)
print("UNIFICANDO ARQUIVOS")
print("=" * 70)


arquivo_saida = PASTA / NOME_ARQUIVO_SAIDA

primeiro_chunk = True


try:

    for arquivo in arquivos:

        print(
            f"\nAdicionando: {arquivo.name}"
        )

        for chunk in pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str,
            chunksize=TAMANHO_CHUNK
        ):

            chunk.columns = chunk.columns.str.strip()

            chunk = chunk[colunas_referencia]


            if primeiro_chunk:

                chunk.to_csv(
                    arquivo_saida,
                    sep=";",
                    encoding="utf-8-sig",
                    index=False,
                    mode="w"
                )

                primeiro_chunk = False


            else:

                chunk.to_csv(
                    arquivo_saida,
                    sep=";",
                    encoding="utf-8-sig",
                    index=False,
                    mode="a",
                    header=False
                )


    print("\n" + "=" * 70)
    print("UNIFICAÇÃO CONCLUÍDA")
    print("=" * 70)

    print(
        f"\nArquivo criado em:"
    )

    print(
        arquivo_saida
    )

    print(
        "\n✓ A ordem das linhas foi preservada."
    )

    print(
        "✓ Os arquivos foram processados na ordem alfabética."
    )

    print(
        "✓ A ordem das linhas dentro de cada arquivo foi preservada."
    )

    print(
        "✓ Separador utilizado: ;"
    )

    print(
        "✓ Codificação utilizada: UTF-8 com BOM"
    )


except Exception as erro:

    print(
        f"\n✗ ERRO DURANTE A UNIFICAÇÃO: {erro}"
    )

    print(
        "\nO arquivo de saída pode ter sido criado "
        "parcialmente."
    )


input("\nPressione ENTER para sair...")