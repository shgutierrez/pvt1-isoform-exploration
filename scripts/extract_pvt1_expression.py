"""
Extrai a expressão de PVT1 dos arquivos STAR - Counts (GDC) de uma coorte
e gera uma tabela com uma linha por amostra.

Estrutura esperada (a do projeto):
    cohorts/<grupo>/manifest.tsv     manifesto do GDC (id, filename, md5, size, state)
    cohorts/<grupo>/samples/         arquivos baixados (busca recursiva)

Uso (dentro de ~/linfoma_lncRNA, com `conda activate bioinfo`):
    python scripts/extract_pvt1_expression.py --grupo normal
    python scripts/extract_pvt1_expression.py --grupo primary
    python scripts/extract_pvt1_expression.py --grupo recurrent

Saída: resultados/<grupo>_pvt1_expression.csv
    sample_id, group, pvt1_tpm  (+ colunas de apoio para QC)

Cada arquivo STAR - Counts tem:
  - uma linha de comentário inicial (# gene-model: GENCODE v36)
  - 4 linhas de resumo (N_unmapped, N_multimapping, N_noFeature, N_ambiguous)
  - uma linha por gene, com contagens brutas e TPM/FPKM
Atenção: são dados de nível de GENE. Não há informação de isoformas aqui.
"""

import argparse
from pathlib import Path

import pandas as pd

PVT1_ID = "ENSG00000249859"  # sem a versão (no seu arquivo aparece .12)


def ler_star_counts(caminho):
    """Lê um arquivo STAR - Counts; devolve (linhas de genes, linhas de resumo)."""
    tabela = pd.read_csv(caminho, sep="\t", comment="#")
    eh_resumo = tabela["gene_id"].str.startswith("N_")
    return tabela[~eh_resumo], tabela[eh_resumo]


def extrair_pvt1(caminho):
    genes, resumo = ler_star_counts(caminho)

    pvt1 = genes[genes["gene_id"].str.split(".").str[0] == PVT1_ID]
    if len(pvt1) != 1:
        raise ValueError(f"{caminho}: esperava 1 linha de PVT1, achei {len(pvt1)}")
    pvt1 = pvt1.iloc[0]

    resumo = resumo.set_index("gene_id")["unstranded"]
    return {
        "pvt1_tpm": pvt1["tpm_unstranded"],
        "pvt1_counts": pvt1["unstranded"],
        "pvt1_fpkm_uq": pvt1["fpkm_uq_unstranded"],
        # QC: profundidade de cada amostra (amostras muito rasas merecem cuidado)
        "reads_em_genes": genes["unstranded"].sum(),
        "n_unmapped": resumo.get("N_unmapped"),
    }


def eh_star_counts(caminho):
    """Confere o cabeçalho, porque os arquivos baixados pelo UUID podem não ter extensão."""
    try:
        with open(caminho) as f:
            primeiras = f.readline() + f.readline()
    except UnicodeDecodeError:
        return False
    return "gene_id" in primeiras and "tpm_unstranded" in primeiras


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--grupo", required=True, help="normal, primary ou recurrent")
    parser.add_argument("--base", type=Path, default=Path("cohorts"))
    parser.add_argument("--saida", type=Path)
    args = parser.parse_args()

    pasta = args.base / args.grupo
    saida = args.saida or Path("resultados") / f"{args.grupo}_pvt1_expression.csv"

    # Mapa nome-do-arquivo -> UUID do arquivo, a partir do manifesto do GDC
    manifesto = pasta / "manifest.tsv"
    nome_para_uuid = {}
    if manifesto.exists():
        m = pd.read_csv(manifesto, sep="\t")
        nome_para_uuid = dict(zip(m["filename"], m["id"]))
        print(f"Manifesto: {len(m)} arquivos listados")

    arquivos = sorted(p for p in (pasta / "samples").rglob("*")
                      if p.is_file() and eh_star_counts(p))
    if not arquivos:
        raise SystemExit(f"Nenhum arquivo STAR - Counts em {pasta / 'samples'}")
    print(f"{len(arquivos)} arquivos STAR - Counts encontrados")

    linhas = []
    for arq in arquivos:
        # sample_id = UUID do arquivo no GDC (pelo manifesto, pela pasta ou pelo nome)
        sample_id = nome_para_uuid.get(arq.name)
        if sample_id is None:
            sample_id = arq.parent.name if arq.parent.name in nome_para_uuid.values() else arq.name
        linhas.append({"sample_id": sample_id, "group": args.grupo,
                       "file_name": arq.name, **extrair_pvt1(arq)})

    df = pd.DataFrame(linhas)

    if nome_para_uuid and len(df) != len(nome_para_uuid):
        print(f"Aviso: manifesto tem {len(nome_para_uuid)} arquivos, encontrei {len(df)}")
    if df["sample_id"].duplicated().any():
        print("Aviso: há sample_id repetido, confira os downloads")

    saida.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(saida, index=False)

    print(df[["pvt1_tpm", "pvt1_counts", "reads_em_genes"]].describe().round(2))
    print(f"Amostras com PVT1 TPM = 0: {(df['pvt1_tpm'] == 0).sum()}")
    print(f"Tabela salva em {saida}")


if __name__ == "__main__":
    main()
