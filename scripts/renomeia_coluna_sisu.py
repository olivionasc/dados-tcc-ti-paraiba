import pandas as pd
from pathlib import Path
import csv
import os
import stat

# CONFIGURAÇÃO
# ============================================================

PASTA = Path(r"D:\Users\Olívio\TCC\dados\csvs\backups\sisu - backup completo\sisu")


# ============================================================
# MAPA
# ESQUERDA = NOME ATUAL
# DIREITA = NOVO NOME
# ============================================================

MAPA_COLUNAS = {
    "NU_ANO": "ANO",
    "NU_EDICAO": "EDICAO",
    "SG_UF_IES": "UF_IES",
    "NO_CAMPUS": "NOME_CAMPUS",
    "CO_IES_CURSO": "CODIGO_CURSO",
    "NO_CURSO": "NOME_CURSO",
    "TP_MOD_CONCORRENCIA": "TIPO_MOD_CONCORRENCIA",
    "DS_MOD_CONCORRENCIA": "MOD_CONCORRENCIA",
    "ST_OPCAO": "OPCAO",
    "ST_APROVADO": "APROVADO",
    "NU_CLASSIFICACAO": "CLASSIFICACAO",
    "NU_NOTACORTE": "NOTA_CORTE",
    "ST_MATRICULA": "MATRICULA",
    "NU_NOTA_CANDIDATO": "NOTA_CANDIDATO"
}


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

        df = pd.read_csv(
            arquivo,
            sep=separador,
            encoding=encoding,
            dtype=str
        )


        # Remove espaços extras dos nomes
        df.columns = df.columns.str.strip()

        renomeadas = []
        conflitos = []

        for nome_atual, novo_nome in MAPA_COLUNAS.items():

            if nome_atual in df.columns:

                if novo_nome not in df.columns:

                    df.rename(
                        columns={
                            nome_atual: novo_nome
                        },
                        inplace=True
                    )

                    renomeadas.append(
                        f"{nome_atual} → {novo_nome}"
                    )

                else:

                    conflitos.append(
                        f"{nome_atual} → {novo_nome}"
                    )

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

        if renomeadas:

            print("Colunas renomeadas:")

            for item in renomeadas:
                print(f"  ✓ {item}")

        else:

            print("Nenhuma coluna precisou ser renomeada.")


        if conflitos:

            print("\n⚠ Conflitos encontrados:")

            for item in conflitos:
                print(
                    f"  ! {item} "
                    "(o novo nome já existia no arquivo)"
                )


        print("✓ Arquivo salvo com sucesso.")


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