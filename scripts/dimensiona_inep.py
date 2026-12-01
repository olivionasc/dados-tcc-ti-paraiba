import pandas as pd
from pathlib import Path
import shutil


# ============================================================
# CONFIGURAÇÃO
# ============================================================

# Pasta onde estão os CSVs originais
PASTA_ORIGEM = Path(
    r"C:\projetos\TCC\dados\inep"
)

# Pasta onde será criado o modelo dimensional
PASTA_SAIDA = (
    PASTA_ORIGEM / "modelo_dimensional"
)

# Quantidade de linhas processadas por vez
TAMANHO_CHUNK = 100000


# ============================================================
# COLUNAS DA BASE ORIGINAL
# ============================================================

COLUNAS_BASE = [
    "NU_ANO_CENSO",
    "SG_UF",
    "TP_REDE",
    "CO_IES",

    "NO_CURSO",
    "CO_CINE_ROTULO",
    "CO_CINE_AREA_GERAL",
    "NO_CINE_ROTULO",

    "QT_ING_PROCESCPUBLICA",
    "QT_ING_PROCESCPRIVADA",
    "QT_MAT_PROCESCPUBLICA",
    "QT_MAT_PROCESCPRIVADA",
    "QT_CONC_PROCESCPUBLICA",
    "QT_CONC_PROCESCPRIVADA",

    "QT_ING_RVSOCIAL_RF",
    "QT_MAT_RVSOCIAL_RF",
    "QT_CONC_RVSOCIAL_RF",

    "QT_ING",
    "QT_MAT",
    "QT_CONC",

    "QT_SIT_DESVINCULADO",
    "QT_SIT_TRANCADA",
    "QT_SIT_TRANSFERIDO",

    "QT_ING_APOIO_SOCIAL",
    "QT_MAT_APOIO_SOCIAL",
    "QT_CONC_APOIO_SOCIAL"
]


# ============================================================
# DEFINIÇÃO DAS DIMENSÕES
# ============================================================

DIMENSOES = {

    "DIM_TEMPO_CENSO": {
        "sk": "SK_TEMPO",
        "colunas": [
            "NU_ANO_CENSO"
        ]
    },

    "DIM_IES_CENSO": {
        "sk": "SK_IES",
        "colunas": [
            "CO_IES",
            "TP_REDE"
        ]
    },

    "DIM_LOCALIZACAO_CENSO": {
        "sk": "SK_LOCALIZACAO",
        "colunas": [
            "SG_UF"
        ]
    },

    "DIM_CURSO_CENSO": {
        "sk": "SK_CURSO",
        "colunas": [
            "NO_CURSO",
            "CO_CINE_ROTULO",
            "CO_CINE_AREA_GERAL",
            "NO_CINE_ROTULO"
        ]
    }
}


# ============================================================
# COLUNAS DA FATO
# ============================================================

COLUNAS_FATO = [
    "ID_FATO",
    "SK_TEMPO",
    "SK_IES",
    "SK_LOCALIZACAO",
    "SK_CURSO",

    "QT_ING_PROCESCPUBLICA",
    "QT_ING_PROCESCPRIVADA",
    "QT_MAT_PROCESCPUBLICA",
    "QT_MAT_PROCESCPRIVADA",
    "QT_CONC_PROCESCPUBLICA",
    "QT_CONC_PROCESCPRIVADA",

    "QT_ING_RVSOCIAL_RF",
    "QT_MAT_RVSOCIAL_RF",
    "QT_CONC_RVSOCIAL_RF",

    "QT_ING",
    "QT_MAT",
    "QT_CONC",

    "QT_SIT_DESVINCULADO",
    "QT_SIT_TRANCADA",
    "QT_SIT_TRANSFERIDO",

    "QT_ING_APOIO_SOCIAL",
    "QT_MAT_APOIO_SOCIAL",
    "QT_CONC_APOIO_SOCIAL"
]


# ============================================================
# LOCALIZAR ARQUIVOS
# ============================================================

arquivos = sorted(
    PASTA_ORIGEM.glob("*.csv")
)


if not arquivos:

    print(
        "Nenhum arquivo CSV encontrado."
    )

    exit()


print(
    "=" * 70
)

print(
    "ARQUIVOS ENCONTRADOS"
)

print(
    "=" * 70
)

for arquivo in arquivos:

    print(
        f"- {arquivo.name}"
    )

print(
    f"\nTotal: {len(arquivos)} arquivos"
)


# ============================================================
# FUNÇÃO PARA OBTER COLUNAS
# ============================================================

def obter_colunas(arquivo):

    df = pd.read_csv(
        arquivo,
        sep=";",
        encoding="utf-8-sig",
        dtype=str,
        nrows=0
    )

    df.columns = (
        df.columns
        .str.strip()
    )

    return list(
        df.columns
    )


# ============================================================
# VALIDAR ESTRUTURA
# ============================================================

print(
    "\n" + "=" * 70
)

print(
    "VALIDANDO ESTRUTURA DOS ARQUIVOS"
)

print(
    "=" * 70
)


for arquivo in arquivos:

    try:

        colunas = obter_colunas(
            arquivo
        )


        faltantes = [
            coluna
            for coluna in COLUNAS_BASE
            if coluna not in colunas
        ]


        if faltantes:

            print(
                f"\nX {arquivo.name}"
            )

            print(
                "Colunas faltantes:"
            )

            for coluna in faltantes:

                print(
                    f"  - {coluna}"
                )

            print(
                "\nProcessamento interrompido."
            )

            exit()


        print(
            f"✓ {arquivo.name}"
        )


    except Exception as erro:

        print(
            f"X Erro em {arquivo.name}: {erro}"
        )

        exit()


# ============================================================
# PREPARAR PASTA DE SAÍDA
# ============================================================

print(
    "\n" + "=" * 70
)

print(
    "PREPARANDO PASTA DE SAÍDA"
)

print(
    "=" * 70
)


PASTA_SAIDA.mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================
# REMOVER MODELO ANTERIOR
# ============================================================

PASTAS_MODELO = [
    "DIM_TEMPO_CENSO",
    "DIM_IES_CENSO",
    "DIM_LOCALIZACAO_CENSO",
    "DIM_CURSO_CENSO",
    "FATO_CENSO"
]


for nome_pasta in PASTAS_MODELO:

    pasta = (
        PASTA_SAIDA
        / nome_pasta
    )


    if pasta.exists():

        shutil.rmtree(
            pasta
        )

        print(
            f"✓ Removida: {nome_pasta}"
        )


# ============================================================
# CRIAR PASTAS
# ============================================================

for nome_dimensao in DIMENSOES:

    (
        PASTA_SAIDA
        / nome_dimensao
    ).mkdir(
        parents=True,
        exist_ok=True
    )


pasta_fato = (
    PASTA_SAIDA
    / "FATO_CENSO"
)


pasta_fato.mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================
# DICIONÁRIOS DAS CHAVES
# ============================================================

dim_sks = {
    nome: {}
    for nome in DIMENSOES
}


dim_proximo_sk = {
    nome: 1
    for nome in DIMENSOES
}


# ============================================================
# PRIMEIRA PASSAGEM
#
# DESCOBRIR OS MEMBROS DAS DIMENSÕES
# E CRIAR AS SKs
# ============================================================

print(
    "\n" + "=" * 70
)

print(
    "CRIANDO CHAVES DAS DIMENSÕES"
)

print(
    "=" * 70
)


for arquivo in arquivos:

    print(
        f"\nAnalisando: {arquivo.name}"
    )


    for chunk in pd.read_csv(
        arquivo,
        sep=";",
        encoding="utf-8-sig",
        dtype=str,
        usecols=COLUNAS_BASE,
        chunksize=TAMANHO_CHUNK
    ):

        chunk.columns = (
            chunk.columns
            .str.strip()
        )


        # ----------------------------------------------------
        # NORMALIZAR VALORES
        # ----------------------------------------------------

        for coluna in COLUNAS_BASE:

            chunk[coluna] = (
                chunk[coluna]
                .fillna("")
                .astype(str)
                .str.strip()
            )


        # ====================================================
        # DIM_TEMPO_CENSO
        # ====================================================

        dados_tempo = (
            chunk[
                [
                    "NU_ANO_CENSO"
                ]
            ]
            .drop_duplicates()
        )


        for valores in dados_tempo.itertuples(
            index=False,
            name=None
        ):

            chave = tuple(
                valores
            )


            if chave not in dim_sks[
                "DIM_TEMPO_CENSO"
            ]:

                dim_sks[
                    "DIM_TEMPO_CENSO"
                ][chave] = (
                    dim_proximo_sk[
                        "DIM_TEMPO_CENSO"
                    ]
                )

                dim_proximo_sk[
                    "DIM_TEMPO_CENSO"
                ] += 1


        # ====================================================
        # DIM_IES_CENSO
        #
        # IMPORTANTE:
        # A chave natural da IES é SOMENTE CO_IES.
        #
        # TP_REDE é um atributo da dimensão.
        # ====================================================

        dados_ies = (
            chunk[
                [
                    "CO_IES",
                    "TP_REDE"
                ]
            ]
            .drop_duplicates(
                subset=[
                    "CO_IES"
                ]
            )
        )


        for (
            co_ies,
            tp_rede
        ) in dados_ies.itertuples(
            index=False,
            name=None
        ):

            chave = co_ies


            if chave not in dim_sks[
                "DIM_IES_CENSO"
            ]:

                dim_sks[
                    "DIM_IES_CENSO"
                ][chave] = (
                    dim_proximo_sk[
                        "DIM_IES_CENSO"
                    ]
                )

                dim_proximo_sk[
                    "DIM_IES_CENSO"
                ] += 1


        # ====================================================
        # DIM_LOCALIZACAO_CENSO
        # ====================================================

        dados_localizacao = (
            chunk[
                [
                    "SG_UF"
                ]
            ]
            .drop_duplicates()
        )


        for valores in (
            dados_localizacao.itertuples(
                index=False,
                name=None
            )
        ):

            chave = tuple(
                valores
            )


            if chave not in dim_sks[
                "DIM_LOCALIZACAO_CENSO"
            ]:

                dim_sks[
                    "DIM_LOCALIZACAO_CENSO"
                ][chave] = (
                    dim_proximo_sk[
                        "DIM_LOCALIZACAO_CENSO"
                    ]
                )

                dim_proximo_sk[
                    "DIM_LOCALIZACAO_CENSO"
                ] += 1


        # ====================================================
        # DIM_CURSO_CENSO
        # ====================================================

        colunas_curso = [
            "NO_CURSO",
            "CO_CINE_ROTULO",
            "CO_CINE_AREA_GERAL",
            "NO_CINE_ROTULO"
        ]


        dados_curso = (
            chunk[
                colunas_curso
            ]
            .drop_duplicates()
        )


        for valores in (
            dados_curso.itertuples(
                index=False,
                name=None
            )
        ):

            chave = tuple(
                valores
            )


            if chave not in dim_sks[
                "DIM_CURSO_CENSO"
            ]:

                dim_sks[
                    "DIM_CURSO_CENSO"
                ][chave] = (
                    dim_proximo_sk[
                        "DIM_CURSO_CENSO"
                    ]
                )

                dim_proximo_sk[
                    "DIM_CURSO_CENSO"
                ] += 1


# ============================================================
# RESUMO DAS DIMENSÕES
# ============================================================

print(
    "\n" + "=" * 70
)

print(
    "MEMBROS ENCONTRADOS"
)

print(
    "=" * 70
)


for nome_dimensao in DIMENSOES:

    print(
        f"{nome_dimensao}: "
        f"{len(dim_sks[nome_dimensao]):,}"
    )


# ============================================================
# CONTROLE GLOBAL
#
# NÃO É RESETADO A CADA ARQUIVO.
#
# Isso garante que um membro só seja gravado uma vez,
# no primeiro arquivo em que ele aparecer.
# ============================================================

chaves_gravadas = {
    nome_dimensao: set()
    for nome_dimensao in DIMENSOES
}


# ============================================================
# SEGUNDA PASSAGEM
#
# CRIAR FATO E DIMENSÕES
# ============================================================

print(
    "\n" + "=" * 70
)

print(
    "GERANDO MODELO DIMENSIONAL"
)

print(
    "=" * 70
)


proximo_id_fato = 1


for arquivo in arquivos:

    print(
        f"\nProcessando: {arquivo.name}"
    )


    # ========================================================
    # CAMINHO DA FATO
    # ========================================================

    caminho_fato = (
        pasta_fato
        / arquivo.name
    )


    fato_iniciado = False


    total_linhas = 0


    # ========================================================
    # PROCESSAR EM CHUNKS
    # ========================================================

    for chunk in pd.read_csv(
        arquivo,
        sep=";",
        encoding="utf-8-sig",
        dtype=str,
        usecols=COLUNAS_BASE,
        chunksize=TAMANHO_CHUNK
    ):

        chunk.columns = (
            chunk.columns
            .str.strip()
        )


        # ----------------------------------------------------
        # NORMALIZAR VALORES
        # ----------------------------------------------------

        for coluna in COLUNAS_BASE:

            chunk[coluna] = (
                chunk[coluna]
                .fillna("")
                .astype(str)
                .str.strip()
            )


        quantidade_linhas = len(
            chunk
        )


        total_linhas += (
            quantidade_linhas
        )


        # ====================================================
        # SK_TEMPO
        # ====================================================

        chunk["SK_TEMPO"] = [

            dim_sks[
                "DIM_TEMPO_CENSO"
            ][
                (ano,)
            ]

            for ano in chunk[
                "NU_ANO_CENSO"
            ]
        ]


        # ====================================================
        # SK_IES
        # ====================================================

        chunk["SK_IES"] = [

            dim_sks[
                "DIM_IES_CENSO"
            ][
                co_ies
            ]

            for co_ies in chunk[
                "CO_IES"
            ]
        ]


        # ====================================================
        # SK_LOCALIZACAO
        # ====================================================

        chunk["SK_LOCALIZACAO"] = [

            dim_sks[
                "DIM_LOCALIZACAO_CENSO"
            ][
                (uf,)
            ]

            for uf in chunk[
                "SG_UF"
            ]
        ]


        # ====================================================
        # SK_CURSO
        # ====================================================

        chunk["SK_CURSO"] = [

            dim_sks[
                "DIM_CURSO_CENSO"
            ][
                (
                    no_curso,
                    co_cine_rotulo,
                    co_cine_area,
                    no_cine_rotulo
                )
            ]

            for (
                no_curso,
                co_cine_rotulo,
                co_cine_area,
                no_cine_rotulo
            ) in chunk[
                [
                    "NO_CURSO",
                    "CO_CINE_ROTULO",
                    "CO_CINE_AREA_GERAL",
                    "NO_CINE_ROTULO"
                ]
            ].itertuples(
                index=False,
                name=None
            )
        ]


        # ====================================================
        # ID_FATO
        # ====================================================

        chunk.insert(
            0,
            "ID_FATO",
            range(
                proximo_id_fato,
                proximo_id_fato
                + quantidade_linhas
            )
        )


        proximo_id_fato += (
            quantidade_linhas
        )


        # ====================================================
        # GRAVAR FATO
        # ====================================================

        fato = chunk[
            COLUNAS_FATO
        ]


        fato.to_csv(
            caminho_fato,
            sep=";",
            encoding="utf-8-sig",
            index=False,
            mode="a",
            header=not fato_iniciado
        )


        fato_iniciado = True


        # ====================================================
        # FUNÇÃO PARA GRAVAR DIMENSÃO
        # ====================================================

        def gravar_dimensao(
            nome_dimensao,
            dados,
            arquivo_atual
        ):

            if dados.empty:
                return


            configuracao = DIMENSOES[
                nome_dimensao
            ]


            registros = []


            for valores in dados.itertuples(
                index=False,
                name=None
            ):

                # ------------------------------------------------
                # CORREÇÃO DA DIM_IES_CENSO
                #
                # A chave da DIM_IES_CENSO é somente CO_IES.
                # ------------------------------------------------

                if (
                    nome_dimensao
                    == "DIM_IES_CENSO"
                ):

                    chave = valores[0]

                else:

                    chave = tuple(
                        valores
                    )


                # ------------------------------------------------
                # SE JÁ FOI GRAVADO, IGNORAR
                # ------------------------------------------------

                if chave in chaves_gravadas[
                    nome_dimensao
                ]:

                    continue


                # ------------------------------------------------
                # OBTER SK
                # ------------------------------------------------

                sk = dim_sks[
                    nome_dimensao
                ][chave]


                # ------------------------------------------------
                # ADICIONAR REGISTRO
                # ------------------------------------------------

                registros.append(
                    [
                        sk
                    ]
                    + list(valores)
                )


                # ------------------------------------------------
                # MARCAR COMO GRAVADO
                # ------------------------------------------------

                chaves_gravadas[
                    nome_dimensao
                ].add(
                    chave
                )


            # ----------------------------------------------------
            # NÃO CRIAR ARQUIVO SE NÃO EXISTIREM
            # NOVOS REGISTROS
            # ----------------------------------------------------

            if not registros:

                return


            # ----------------------------------------------------
            # PASTA DA DIMENSÃO
            # ----------------------------------------------------

            pasta_dimensao = (
                PASTA_SAIDA
                / nome_dimensao
            )


            caminho = (
                pasta_dimensao
                / arquivo_atual.name
            )


            # ----------------------------------------------------
            # MONTAR TABELA
            # ----------------------------------------------------

            tabela = pd.DataFrame(
                registros,
                columns=[
                    configuracao["sk"]
                ]
                + configuracao["colunas"]
            )


            # ----------------------------------------------------
            # PRIMEIRA GRAVAÇÃO DO ARQUIVO
            # ----------------------------------------------------

            if not caminho.exists():

                tabela.to_csv(
                    caminho,
                    sep=";",
                    encoding="utf-8-sig",
                    index=False,
                    mode="w"
                )


            # ----------------------------------------------------
            # ACRESCENTAR REGISTROS
            # ----------------------------------------------------

            else:

                tabela.to_csv(
                    caminho,
                    sep=";",
                    encoding="utf-8-sig",
                    index=False,
                    mode="a",
                    header=False
                )


        # ====================================================
        # DIM_TEMPO_CENSO
        # ====================================================

        gravar_dimensao(
            "DIM_TEMPO_CENSO",

            chunk[
                [
                    "NU_ANO_CENSO"
                ]
            ].drop_duplicates(),

            arquivo
        )


        # ====================================================
        # DIM_IES_CENSO
        # ====================================================

        gravar_dimensao(
            "DIM_IES_CENSO",

            chunk[
                [
                    "CO_IES",
                    "TP_REDE"
                ]
            ].drop_duplicates(
                subset=[
                    "CO_IES"
                ]
            ),

            arquivo
        )


        # ====================================================
        # DIM_LOCALIZACAO_CENSO
        # ====================================================

        gravar_dimensao(
            "DIM_LOCALIZACAO_CENSO",

            chunk[
                [
                    "SG_UF"
                ]
            ].drop_duplicates(),

            arquivo
        )


        # ====================================================
        # DIM_CURSO_CENSO
        # ====================================================

        gravar_dimensao(
            "DIM_CURSO_CENSO",

            chunk[
                [
                    "NO_CURSO",
                    "CO_CINE_ROTULO",
                    "CO_CINE_AREA_GERAL",
                    "NO_CINE_ROTULO"
                ]
            ].drop_duplicates(),

            arquivo
        )


    print(
        f"✓ Linhas processadas: "
        f"{total_linhas:,}"
    )


# ============================================================
# VERIFICAÇÃO FINAL
# ============================================================

print(
    "\n" + "=" * 70
)

print(
    "VERIFICAÇÃO FINAL"
)

print(
    "=" * 70
)


# ------------------------------------------------------------
# DIMENSÕES
# ------------------------------------------------------------

for nome_dimensao in DIMENSOES:

    pasta = (
        PASTA_SAIDA
        / nome_dimensao
    )


    arquivos_dimensao = sorted(
        pasta.glob("*.csv")
    )


    print(
        f"\n{nome_dimensao}:"
    )


    if not arquivos_dimensao:

        print(
            "  Nenhum arquivo criado."
        )

        continue


    total_registros = 0


    for arquivo in arquivos_dimensao:

        df = pd.read_csv(
            arquivo,
            sep=";",
            encoding="utf-8-sig",
            dtype=str
        )


        quantidade = len(
            df
        )


        total_registros += (
            quantidade
        )


        print(
            f"  ✓ {arquivo.name}: "
            f"{quantidade:,} registros"
        )


    print(
        f"  Total: "
        f"{total_registros:,}"
    )


# ------------------------------------------------------------
# FATO
# ------------------------------------------------------------

print(
    "\nFATO_CENSO:"
)


arquivos_fato = sorted(
    pasta_fato.glob("*.csv")
)


total_fato = 0


for arquivo in arquivos_fato:

    df = pd.read_csv(
        arquivo,
        sep=";",
        encoding="utf-8-sig",
        dtype=str
    )


    quantidade = len(
        df
    )


    total_fato += (
        quantidade
    )


    print(
        f"  ✓ {arquivo.name}: "
        f"{quantidade:,} registros"
    )


# ============================================================
# RESULTADO FINAL
# ============================================================

print(
    "\n" + "=" * 70
)

print(
    "MODELO DIMENSIONAL DO CENSO CONCLUÍDO"
)

print(
    "=" * 70
)

print(
    "\nPasta de saída:"
)

print(
    PASTA_SAIDA
)

print(
    f"\nTotal de registros da FATO_CENSO: "
    f"{total_fato:,}"
)

print(
    "\nPastas criadas:"
)

for nome_dimensao in DIMENSOES:

    print(
        f"  ✓ {nome_dimensao}"
    )

print(
    "  ✓ FATO_CENSO"
)

print(
    "\n✓ Separador: ;"
)

print(
    "✓ Codificação: UTF-8 com BOM"
)

print(
    f"✓ Processamento em chunks de "
    f"{TAMANHO_CHUNK:,} linhas"
)

print(
    "✓ Arquivos originais preservados"
)

print(
    "✓ Membros das dimensões não são duplicados"
)

print(
    "✓ Cada membro dimensional é gravado "
    "somente uma vez"
)

print(
    "✓ A DIM_IES_CENSO utiliza somente "
    "CO_IES como chave natural"
)

print(
    "✓ Arquivos de dimensão sem registros "
    "novos não são criados"
)

print(
    "✓ Ordem das linhas da fato preservada"
)

print(
    "\n" + "=" * 70
)