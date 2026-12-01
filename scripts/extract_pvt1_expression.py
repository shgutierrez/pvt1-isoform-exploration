"""
Extrai o TPM de PVT1 de cada amostra de uma coorte (arquivos STAR - Counts do GDC)
e salva uma tabela com uma linha por amostra.

Construído passo a passo em 01/12/2026, a partir da coorte normal (n = 21).

Uso (dentro de ~/linfoma_lncRNA, com `conda activate bioinfo`):
    python scripts/extract_pvt1_expression.py
"""

from pathlib import Path

import pandas as pd

# Qual coorte processar e onde salvar o resultado
GRUPO = "normal"
PASTA = Path("cohorts") / GRUPO / "samples"
SAIDA = Path("resultados") / f"{GRUPO}_pvt1_expression.csv"


def tpm_pvt1(caminho):
    """Lê um arquivo STAR - Counts e devolve o TPM de PVT1."""
    # sep="\t": colunas separadas por tabulação
    # comment="#": pula a linha "# gene-model: GENCODE v36"
    tabela = pd.read_csv(caminho, sep="\t", comment="#")
    # Máscara booleana: True só na linha do PVT1
    pvt1 = tabela[tabela["gene_name"] == "PVT1"]
    # .iloc[0] tira o número de dentro da tabela de 1 linha
    return pvt1["tpm_unstranded"].iloc[0]


# Lista os arquivos da pasta, em ordem, ignorando itens ocultos (como .git)
arquivos = [a for a in sorted(PASTA.iterdir()) if not a.name.startswith(".")]
print(f"{len(arquivos)} arquivos encontrados em {PASTA}")

# Uma linha (dicionário) por amostra
linhas = []
for a in arquivos:
    linhas.append({"sample_id": a.name, "group": GRUPO, "pvt1_tpm": tpm_pvt1(a)})

# Junta tudo numa tabela e salva
df = pd.DataFrame(linhas)
print(df["pvt1_tpm"].describe())

SAIDA.parent.mkdir(exist_ok=True)
df.to_csv(SAIDA, index=False)
print(f"Tabela salva em {SAIDA}")
