import pandas as pd
from pathlib import Path
import shutil


# ============================================================
# CONFIGURAÇÃO
# ============================================================

# Pasta onde estão os CSVs originais
PASTA_ORIGEM = Path(
    r"C:\projetos\TCC\dados\sisu"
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
    "ANO",
    "UF_IES",
    "EDICAO",
    "SIGLA_IES",
    "NOME_CAMPUS",
    "CODIGO_CURSO",
    "NOME_CURSO",
    "TP_COTA",
    "TIPO_MOD_CONCORRENCIA",
    "MOD_CONCORRENCIA",
    "QT_VAGAS_CONCORRENCIA",
    "OPCAO",
    "APROVADO",
    "CLASSIFICACAO",
    "NOTA_CORTE",
    "MATRICULA",
    "NOTA_CANDIDATO"
]


# ============================================================
# DIMENSÕES
# ============================================================

DIMENSOES = {

    "DIM_TEMPO_SISU": {
        "sk": "SK_TEMPO",
        "colunas": [
            "ANO",
            "EDICAO"
        ]
    },

    "DIM_IES_SISU": {
        "sk": "SK_IES",
        "colunas": [
            "SIGLA_IES",
            "UF_IES"
        ]
    },

    "DIM_CAMPUS_SISU": {
        "sk": "SK_CAMPUS",
        "colunas": [
            "SK_IES",
            "NOME_CAMPUS"
        ]
    },

    "DIM_CURSO_SISU": {
        "sk": "SK_CURSO",
        "colunas": [
            "CODIGO_CURSO",
            "NOME_CURSO"
        ]
    },

    "DIM_CONCORRENCIA_SISU": {
        "sk": "SK_CONCORRENCIA",
        "colunas": [
            "TP_COTA",
            "TIPO_MOD_CONCORRENCIA",
            "MOD_CONCORRENCIA"
        ]
    }
}


# ============================================================
# FATO
# ============================================================

COLUNAS_FATO = [
    "ID_REGISTRO",
    "SK_TEMPO",
    "SK_IES",
    "SK_CAMPUS",
    "SK_CURSO",
    "SK_CONCORRENCIA",
    "OPCAO",
    "APROVADO",
    "CLASSIFICACAO",
    "MATRICULA",
    "NOTA_CANDIDATO",
    "QT_VAGAS_CONCORRENCIA",
    "NOTA_CORTE"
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


print("=" * 70)
print("ARQUIVOS ENCONTRADOS")
print("=" * 70)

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
# REMOVER MODELO DIMENSIONAL ANTERIOR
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


PASTAS_MODELO = [
    "DIM_TEMPO_SISU",
    "DIM_IES_SISU",
    "DIM_CAMPUS_SISU",
    "DIM_CURSO_SISU",
    "DIM_CONCORRENCIA_SISU",
    "FATO_SISU"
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
    / "FATO_SISU"
)

pasta_fato.mkdir(
    parents=True,
    exist_ok=True
)


# ============================================================
# DICIONÁRIOS DAS CHAVES SUBSTITUTAS
# ============================================================

dim_sks = {
    nome_dimensao: {}
    for nome_dimensao in DIMENSOES
}


dim_proximo_sk = {
    nome_dimensao: 1
    for nome_dimensao in DIMENSOES
}


# ============================================================
# PRIMEIRA PASSAGEM
#
# IDENTIFICAR TODOS OS MEMBROS DAS DIMENSÕES
# E ATRIBUIR AS SKs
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
        # DIM_TEMPO
        # ====================================================

        dados = (
            chunk[
                [
                    "ANO",
                    "EDICAO"
                ]
            ]
            .drop_duplicates()
        )


        for valores in dados.itertuples(
            index=False,
            name=None
        ):

            chave = tuple(
                valores
            )

            if chave not in dim_sks[
                "DIM_TEMPO_SISU"
            ]:

                dim_sks[
                    "DIM_TEMPO_SISU"
                ][chave] = (
                    dim_proximo_sk[
                        "DIM_TEMPO_SISU"
                    ]
                )

                dim_proximo_sk[
                    "DIM_TEMPO_SISU"
                ] += 1


        # ====================================================
        # DIM_IES
        #
        # COORDENAÇÃO DA DIMENSÃO:
        # SIGLA_IES + UF_IES
        # ====================================================

        dados = (
            chunk[
                [
                    "SIGLA_IES",
                    "UF_IES"
                ]
            ]
            .drop_duplicates()
        )


        for valores in dados.itertuples(
            index=False,
            name=None
        ):

            chave = tuple(
                valores
            )

            if chave not in dim_sks[
                "DIM_IES_SISU"
            ]:

                dim_sks[
                    "DIM_IES_SISU"
                ][chave] = (
                    dim_proximo_sk[
                        "DIM_IES_SISU"
                    ]
                )

                dim_proximo_sk[
                    "DIM_IES_SISU"
                ] += 1


        # ====================================================
        # DIM_CAMPUS
        #
        # IDENTIFICAÇÃO:
        # SK_IES + NOME_CAMPUS
        # ====================================================

        dados = (
            chunk[
                [
                    "SIGLA_IES",
                    "UF_IES",
                    "NOME_CAMPUS"
                ]
            ]
            .drop_duplicates()
        )


        for (
            sigla_ies,
            uf_ies,
            nome_campus
        ) in dados.itertuples(
            index=False,
            name=None
        ):

            chave_ies = (
                sigla_ies,
                uf_ies
            )


            sk_ies = dim_sks[
                "DIM_IES_SISU"
            ][chave_ies]


            chave_campus = (
                sk_ies,
                nome_campus
            )


            if chave_campus not in dim_sks[
                "DIM_CAMPUS_SISU"
            ]:

                dim_sks[
                    "DIM_CAMPUS_SISU"
                ][chave_campus] = (
                    dim_proximo_sk[
                        "DIM_CAMPUS_SISU"
                    ]
                )

                dim_proximo_sk[
                    "DIM_CAMPUS_SISU"
                ] += 1


        # ====================================================
        # DIM_CURSO
        # ====================================================

        dados = (
            chunk[
                [
                    "CODIGO_CURSO",
                    "NOME_CURSO"
                ]
            ]
            .drop_duplicates()
        )


        for valores in dados.itertuples(
            index=False,
            name=None
        ):

            chave = tuple(
                valores
            )

            if chave not in dim_sks[
                "DIM_CURSO_SISU"
            ]:

                dim_sks[
                    "DIM_CURSO_SISU"
                ][chave] = (
                    dim_proximo_sk[
                        "DIM_CURSO_SISU"
                    ]
                )

                dim_proximo_sk[
                    "DIM_CURSO_SISU"
                ] += 1


        # ====================================================
        # DIM_CONCORRENCIA
        # ====================================================

        dados = (
            chunk[
                [
                    "TP_COTA",
                    "TIPO_MOD_CONCORRENCIA",
                    "MOD_CONCORRENCIA"
                ]
            ]
            .drop_duplicates()
        )


        for valores in dados.itertuples(
            index=False,
            name=None
        ):

            chave = tuple(
                valores
            )

            if chave not in dim_sks[
                "DIM_CONCORRENCIA_SISU"
            ]:

                dim_sks[
                    "DIM_CONCORRENCIA_SISU"
                ][chave] = (
                    dim_proximo_sk[
                        "DIM_CONCORRENCIA_SISU"
                    ]
                )

                dim_proximo_sk[
                    "DIM_CONCORRENCIA_SISU"
                ] += 1


# ============================================================
# MOSTRAR QUANTIDADE DE MEMBROS
# ============================================================

print(
    "\n" + "=" * 70
)
print(
    "MEMBROS ENCONTRADOS NAS DIMENSÕES"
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
# CONTROLE GLOBAL DOS MEMBROS JÁ GRAVADOS
#
# IMPORTANTE:
# FICA FORA DO LOOP DOS ARQUIVOS
# ============================================================

chaves_gravadas = {
    nome_dimensao: set()
    for nome_dimensao in DIMENSOES
}


# ============================================================
# SEGUNDA PASSAGEM
#
# GERAR FATO E DIMENSÕES
# ============================================================

print(
    "\n" + "=" * 70
)
print(
    "GERANDO O MODELO DIMENSIONAL"
)
print(
    "=" * 70
)


proximo_id_registro = 1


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
                "DIM_TEMPO_SISU"
            ][
                (ano, edicao)
            ]

            for ano, edicao in chunk[
                [
                    "ANO",
                    "EDICAO"
                ]
            ].itertuples(
                index=False,
                name=None
            )
        ]


        # ====================================================
        # SK_IES
        # ====================================================

        chunk["SK_IES"] = [

            dim_sks[
                "DIM_IES_SISU"
            ][
                (sigla_ies, uf_ies)
            ]

            for sigla_ies, uf_ies in chunk[
                [
                    "SIGLA_IES",
                    "UF_IES"
                ]
            ].itertuples(
                index=False,
                name=None
            )
        ]


        # ====================================================
        # SK_CAMPUS
        # ====================================================

        chunk["SK_CAMPUS"] = [

            dim_sks[
                "DIM_CAMPUS_SISU"
            ][
                (
                    sk_ies,
                    nome_campus
                )
            ]

            for sk_ies, nome_campus in chunk[
                [
                    "SK_IES",
                    "NOME_CAMPUS"
                ]
            ].itertuples(
                index=False,
                name=None
            )
        ]


        # ====================================================
        # SK_CURSO
        # ====================================================

        chunk["SK_CURSO"] = [

            dim_sks[
                "DIM_CURSO_SISU"
            ][
                (
                    codigo,
                    nome
                )
            ]

            for codigo, nome in chunk[
                [
                    "CODIGO_CURSO",
                    "NOME_CURSO"
                ]
            ].itertuples(
                index=False,
                name=None
            )
        ]


        # ====================================================
        # SK_CONCORRENCIA
        # ====================================================

        chunk[
            "SK_CONCORRENCIA"
        ] = [

            dim_sks[
                "DIM_CONCORRENCIA_SISU"
            ][
                (
                    tp_cota,
                    tipo_mod,
                    mod
                )
            ]

            for (
                tp_cota,
                tipo_mod,
                mod
            ) in chunk[
                [
                    "TP_COTA",
                    "TIPO_MOD_CONCORRENCIA",
                    "MOD_CONCORRENCIA"
                ]
            ].itertuples(
                index=False,
                name=None
            )
        ]


        # ====================================================
        # ID_REGISTRO
        # ====================================================

        chunk.insert(
            0,
            "ID_REGISTRO",
            range(
                proximo_id_registro,
                proximo_id_registro
                + quantidade_linhas
            )
        )

        proximo_id_registro += (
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


            # ----------------------------------------------
            # VERIFICAR APENAS MEMBROS AINDA NÃO GRAVADOS
            # ----------------------------------------------

            for valores in dados.itertuples(
                index=False,
                name=None
            ):

                chave = tuple(
                    valores
                )


                if chave in chaves_gravadas[
                    nome_dimensao
                ]:

                    continue


                sk = dim_sks[
                    nome_dimensao
                ][chave]


                registros.append(
                    [
                        sk
                    ]
                    + list(valores)
                )


                # IMPORTANTE:
                # marcar imediatamente como gravado
                chaves_gravadas[
                    nome_dimensao
                ].add(
                    chave
                )


            # ----------------------------------------------
            # NÃO CRIAR ARQUIVO SE NÃO HOUVER
            # NOVOS REGISTROS
            # ----------------------------------------------

            if not registros:
                return


            pasta_dimensao = (
                PASTA_SAIDA
                / nome_dimensao
            )


            pasta_dimensao.mkdir(
                parents=True,
                exist_ok=True
            )


            caminho = (
                pasta_dimensao
                / arquivo_atual.name
            )


            tabela = pd.DataFrame(
                registros,
                columns=[
                    configuracao["sk"]
                ]
                + configuracao["colunas"]
            )


            tabela.to_csv(
                caminho,
                sep=";",
                encoding="utf-8-sig",
                index=False
            )


        # ====================================================
        # DIM_TEMPO_SISU
        # ====================================================

        gravar_dimensao(
            "DIM_TEMPO_SISU",

            chunk[
                [
                    "ANO",
                    "EDICAO"
                ]
            ].drop_duplicates(),

            arquivo
        )


        # ====================================================
        # DIM_IES_SISU
        # ====================================================

        gravar_dimensao(
            "DIM_IES_SISU",

            chunk[
                [
                    "SIGLA_IES",
                    "UF_IES"
                ]
            ].drop_duplicates(
                subset=[
                    "SIGLA_IES",
                    "UF_IES"
                ]
            ),

            arquivo
        )


        # ====================================================
        # DIM_CAMPUS_SISU
        # ====================================================

        gravar_dimensao(
            "DIM_CAMPUS_SISU",

            chunk[
                [
                    "SK_IES",
                    "NOME_CAMPUS"
                ]
            ].drop_duplicates(),

            arquivo
        )


        # ====================================================
        # DIM_CURSO_SISU
        # ====================================================

        gravar_dimensao(
            "DIM_CURSO_SISU",

            chunk[
                [
                    "CODIGO_CURSO",
                    "NOME_CURSO"
                ]
            ].drop_duplicates(),

            arquivo
        )


        # ====================================================
        # DIM_CONCORRENCIA_SISU
        # ====================================================

        gravar_dimensao(
            "DIM_CONCORRENCIA_SISU",

            chunk[
                [
                    "TP_COTA",
                    "TIPO_MOD_CONCORRENCIA",
                    "MOD_CONCORRENCIA"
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


# ============================================================
# VERIFICAR FATO
# ============================================================

arquivos_fato = sorted(
    pasta_fato.glob("*.csv")
)


print(
    "\nFATO_SISU:"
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
    "MODELO DIMENSIONAL DO SISU CONCLUÍDO"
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
    f"\nTotal de registros da FATO_SISU: "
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
    "  ✓ FATO_SISU"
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
    "✓ Um membro dimensional é gravado somente "
    "no primeiro arquivo em que aparece"
)

print(
    "✓ Arquivos de dimensão sem registros novos "
    "não são criados"
)

print(
    "✓ Ordem das linhas da fato preservada"
)

print(
    "\n" + "=" * 70
)