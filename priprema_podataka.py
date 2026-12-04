
import numpy as np
import pandas as pd
from pathlib import Path

folder = Path("podaci")
folder.mkdir(exist_ok=True)

rng = np.random.default_rng(42)

broj_fajlova = 10
redova_po_fajlu = 200_000

for i in range(broj_fajlova):
    df = pd.DataFrame({
        "zemlja": rng.choice(
            ["Crna Gora", "Srbija", "Hrvatska", "Italija", "Njemacka"],
            size=redova_po_fajlu
        ),
        "iznos": rng.uniform(10, 1000, redova_po_fajlu),
        "vrijeme": rng.integers(1, 1000, redova_po_fajlu)
    })

    df.to_parquet(folder / f"podaci_{i}.parquet", index=False)

    print(f"Kreiran fajl {i + 1}/{broj_fajlova}")

print("Priprema podataka zavrsena!")
