"""
Extrai a expressão de PVT1 de todos os arquivos STAR - Counts baixados do GDC
e monta uma tabela única (uma linha por amostra).

Uso:
    python scripts/extrair_pvt1_star_counts.py \
        --dados dados_brutos/coorte_normal \
        --sample-sheet dados_brutos/coorte_normal/gdc_sample_sheet.tsv \
        --saida resultados/pvt1_coorte_normal.csv

Cada arquivo *.rna_seq.augmented_star_gene_counts.tsv do GDC tem:
  - uma linha de comentário inicial (# gene-model: GENCODE v36)
  - 4 linhas de resumo (N_unmapped, N_multimapping, N_noFeature, N_ambiguous)
  - uma linha por gene, com contagens brutas e TPM/FPKM

Atenção: são dados de nível de GENE. Não há informação de isoformas aqui.
"""

import argparse
from pathlib import Path

import pandas as pd

PVT1_ID = "ENSG00000249859"  # sem a versão (.13 no GENCODE v36)


def ler_star_counts(caminho):
    """Lê um arquivo STAR - Counts e devolve (tabela de genes, resumo de QC)."""
    tabela = pd.read_csv(caminho, sep="\t", comment="#")
    resumo = tabela[tabela["gene_id"].str.startswith("N_")]
    genes = tabela[~tabela["gene_id"].str.startswith("N_")]
    return genes, resumo


def processar_arquivo(caminho):
    genes, resumo = ler_star_counts(caminho)

    pvt1 = genes[genes["gene_id"].str.split(".").str[0] == PVT1_ID]
    if len(pvt1) != 1:
        raise ValueError(f"{caminho.name}: esperava 1 linha de PVT1, achei {len(pvt1)}")
    pvt1 = pvt1.iloc[0]

    # Total de reads atribuídas a genes: útil para QC (profundidade da amostra)
    total_genes = genes["unstranded"].sum()
    n_unmapped = resumo.set_index("gene_id")["unstranded"].get("N_unmapped", float("nan"))

    return {
        "file_name": caminho.name,
        "pvt1_counts": pvt1["unstranded"],
        "pvt1_tpm": pvt1["tpm_unstranded"],
        "pvt1_fpkm_uq": pvt1["fpkm_uq_unstranded"],
        "reads_em_genes": total_genes,
        "n_unmapped": n_unmapped,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dados", required=True, type=Path,
                        help="Pasta com os arquivos baixados do GDC (busca recursiva)")
    parser.add_argument("--sample-sheet", type=Path,
                        help="gdc_sample_sheet.tsv baixado do carrinho do GDC")
    parser.add_argument("--saida", required=True, type=Path)
    args = parser.parse_args()

    arquivos = sorted(args.dados.rglob("*.rna_seq.augmented_star_gene_counts.tsv"))
    if not arquivos:
        raise SystemExit(f"Nenhum arquivo STAR - Counts encontrado em {args.dados}")
    print(f"{len(arquivos)} arquivos encontrados")

    df = pd.DataFrame(processar_arquivo(a) for a in arquivos)

    if args.sample_sheet:
        sheet = pd.read_csv(args.sample_sheet, sep="\t")
        colunas = [c for c in ["File Name", "Project ID", "Case ID", "Sample ID",
                               "Sample Type", "Tissue Type", "Tumor Descriptor"]
                   if c in sheet.columns]
        df = df.merge(sheet[colunas], left_on="file_name", right_on="File Name",
                      how="left").drop(columns="File Name")
        sem_meta = df["Sample ID"].isna().sum()
        if sem_meta:
            print(f"Aviso: {sem_meta} arquivos sem metadados no sample sheet")

    args.saida.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.saida, index=False)

    print(df[["pvt1_counts", "pvt1_tpm", "reads_em_genes"]].describe())
    if "Sample Type" in df.columns:
        print(df.groupby("Sample Type")["pvt1_tpm"].describe())
    if "Case ID" in df.columns:
        repetidos = df["Case ID"].duplicated(keep=False).sum()
        print(f"Amostras de pacientes com mais de um arquivo: {repetidos}")
    print(f"Tabela salva em {args.saida}")


if __name__ == "__main__":
    main()
