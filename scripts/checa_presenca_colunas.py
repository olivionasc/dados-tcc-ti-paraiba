import pandas as pd
from pathlib import Path

# CONFIGURAÇÃO
# ============================================================

PASTA = Path(r"D:\Users\Olívio\TCC\dados\csvs\backups\inep - backup completo\inep")

COLUNAS_ANALISAR = [
    "ANO",
    "UF_IES",
    "SIGLA_IES",
    "NOME_CAMPUS",
    "CODIGO_CURSO",
    "NOME_CURSO",
    "TP_COTA",
    "TIPO_MOD_CONCORRENCIA",
    "MOD_CONCORRENCIA",
    "QT_VAGAS_CONCORRENCIA",
    "APROVADO",
    "CLASSIFICACAO",
    "NOTA_CORTE",
    "MATRICULA",
    "NOTA_CANDIDATO"
]

# ============================================================

arquivos_colunas = {}


for arquivo in sorted(PASTA.glob("*.csv")):

    print("\n" + "=" * 50)
    print(f"ARQUIVO: {arquivo.name}")
    print("=" * 50)

    try:

        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            nrows=0
        )

        colunas = {
            coluna.strip()
            for coluna in df.columns
        }

        arquivos_colunas[arquivo.name] = colunas



        for coluna in COLUNAS_ANALISAR:

            if coluna in colunas:
                print(f"✓ {coluna}")
            else:
                print(f"X {coluna}")


    except Exception as erro:

        print(f"✗ Erro ao ler o arquivo: {erro}")


print("\n\n" + "=" * 60)
print("RESUMO GERAL")
print("=" * 60)


if not arquivos_colunas:

    print("\nNenhum arquivo CSV foi encontrado.")

else:

    total_arquivos = len(arquivos_colunas)

    colunas_presentes_todos = []

    for coluna in COLUNAS_ANALISAR:

        quantidade = sum(
            coluna in colunas
            for colunas in arquivos_colunas.values()
        )

        if quantidade == total_arquivos:
            colunas_presentes_todos.append(coluna)


    print("\nCOLUNAS PRESENTES EM TODOS OS ARQUIVOS:")
    print("-" * 45)

    if colunas_presentes_todos:

        for coluna in colunas_presentes_todos:
            print(f"✓ {coluna}")

    else:

        print("Nenhuma.")


    print("\nCOLUNAS QUE NÃO ESTÃO EM TODOS OS ARQUIVOS:")
    print("-" * 45)

    encontrou_diferentes = False

    for coluna in COLUNAS_ANALISAR:

        arquivos_presentes = [
            nome_arquivo
            for nome_arquivo, colunas in arquivos_colunas.items()
            if coluna in colunas
        ]

        if len(arquivos_presentes) < total_arquivos:

            encontrou_diferentes = True

            print(f"\n{coluna}")
            print(
                f"Presente em {len(arquivos_presentes)} "
                f"de {total_arquivos} arquivos:"
            )

            for nome_arquivo in arquivos_presentes:
                print(f"  ✓ {nome_arquivo}")


    if not encontrou_diferentes:

        print("Todas as colunas estão presentes em todos os arquivos.")


print("\n" + "=" * 60)
print("VERIFICAÇÃO CONCLUÍDA")
print("=" * 60)