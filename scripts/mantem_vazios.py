import pandas as pd
from pathlib import Path

# CONFIGURAÇÃO
# ============================================================

# Caminho completo do arquivo
ARQUIVO = Path(
    r"C:\projetos\TCC\dados\unificadas\Nova pasta\BASE_SISU_C_VAZIOS.csv"
)

COLUNA_ALVO = "CLASSIFICACAO"

NOME_ARQUIVO_SAIDA = "linhas_vazias.csv"

# caminho do arquivo de saída
ARQUIVO_SAIDA = ARQUIVO.parent / NOME_ARQUIVO_SAIDA

# ============================================================

df = pd.read_csv(
    ARQUIVO,
    sep=";",
    encoding="utf-8-sig",
    dtype=str
)

df.columns = df.columns.str.strip()

if COLUNA_ALVO not in df.columns:

    print(
        f"Erro: a coluna '{COLUNA_ALVO}' "
        "não existe no arquivo."
    )

    exit()


mascara_vazia = (
    df[COLUNA_ALVO].isna()
    |
    df[COLUNA_ALVO]
    .fillna("")
    .str.strip()
    .eq("")
)

df_filtrado = df[mascara_vazia].copy()

df_filtrado.to_csv(
    ARQUIVO_SAIDA,
    sep=";",
    encoding="utf-8-sig",
    index=False
)

print("\n===================================")
print("PROCESSAMENTO CONCLUÍDO")
print("===================================")

print(f"Arquivo analisado: {ARQUIVO.name}")
print(f"Coluna analisada: {COLUNA_ALVO}")
print(f"Linhas encontradas: {len(df_filtrado)}")
print(f"Arquivo gerado: {ARQUIVO_SAIDA}")