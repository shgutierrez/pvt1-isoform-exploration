# H3 pilot – how the salmon outputs were produced (2026-12-11)

Run in a cloud Linux container (16 GB RAM, 4 CPUs) because the local WSL has 3.8 GB.
Tools: salmon 2.13.0, sra-tools 3.4.1 (bioconda).

1. Reads: first 10,000,000 read pairs of each run, streamed from the SRA AWS mirror
   fastq-dump -X 10000000 --split-files -O fastq https://sra-pub-run-odp.s3.amazonaws.com/sra/<SRR>/<SRR>
   Note: first 10M spots in sequencer order (not a random subsample).
2. Index: GENCODE v47 transcripts (gencode.v47.transcripts.fa.gz, 385,659 sequences -> 384,354 indexed)
   salmon index -t gencode.v47.transcripts.fa.gz -i salmon_idx_v47 --gencode -k 31 -p 4
3. Quantification (library type auto-detected: ISR in all samples)
   salmon quant -i salmon_idx_v47 -l A -1 <SRR>_1.fastq -2 <SRR>_2.fastq -p 4 --gcBias -o quant/<SRR>

Files here:
- salmon_quant/<SRR>/quant.sf.gz (+ meta_info.json, lib_format_counts.json)
- pvt1_first_exons.csv: first exon of each of the 426 PVT1 transcripts (from raw_data/pvt1_exons_v47.gtf); column tss_group:
  1a_TSS = first exon starts < 127,794,900 (exon 1A 127,794,5xx-127,794,734; RefSeq exon 1 127,794,524-127,794,734)
  intron1_TSS_upstream_p53RE = starts 127,794,900-127,795,739 (upstream of the p53 response element)
  1b_TSS_PVT1b = starts 127,795,740-127,796,100 (between the p53 RE, ~TSS+1238 bp, and exon 1B)
  other_upstream = starts before 127,850,000; internal_TSS = starts >= 127,850,000.
  Exon 1B located with the Barsotti et al. 2012 exon 1B qPCR primers (F TCCCGGAAGCTGCAGAAG, R CCAGGCCACGAGGTTTCTC):
  the 61-bp amplicon maps to chr8:~127,795,915-127,795,976, inside the exon 127,795,894-127,796,008/071 (exon 1B),
  which is also exon 2 of ~29 exon-1A transcripts. MIR1204: chr8:127,795,962-127,796,028.
  Groups were defined after seeing the first samples, guided by Barsotti 2012 Fig. 2A (post-hoc decision).
