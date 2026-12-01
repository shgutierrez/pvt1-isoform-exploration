import os
import subprocess
import sys

import pandas as pd

cohort = sys.argv[1]

manifest = pd.read_csv(f"cohorts/{cohort}/manifest.tsv", sep="\t")

output_dir = f"cohorts/{cohort}/samples"

for uuid in manifest["id"]:
    
    destination = os.path.join(output_dir, uuid)

    if os.path.exists(destination):
        print(f"[SKIP] {uuid}")
        continue

    url = f"https://api.gdc.cancer.gov/data/{uuid}"

    print(f"[DOWNLOAD] {uuid}")

    subprocess.run(
        ["wget", "-O", destination, url],
        check=True
    )
