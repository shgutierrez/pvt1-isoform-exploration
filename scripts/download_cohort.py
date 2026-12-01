import pandas as pd
import os
import subprocess

manifest = pd.read_csv(
    "../cohorts/normal/manifest.tsv",
    sep="\t"
)

output_dir = "../cohorts/normal/samples"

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
