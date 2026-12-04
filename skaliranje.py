
import time
import statistics
import json
import dask.dataframe as dd
from dask.distributed import Client


def izmjeri(broj_radnika):
    vremena = []

    with Client(
        n_workers=broj_radnika,
        threads_per_worker=1
    ):
        # Zagrijavanje
        df = dd.read_parquet("podaci/*.parquet")
        df.groupby("zemlja")["iznos"].mean().compute()

        # Tri mjerenja
        for _ in range(3):
            start = time.perf_counter()

            df = dd.read_parquet("podaci/*.parquet")
            df.groupby("zemlja")["iznos"].mean().compute()

            vremena.append(time.perf_counter() - start)

    return statistics.median(vremena)


def main():
    rezultati = []

    for broj_radnika in [1, 2, 4]:
        vrijeme = izmjeri(broj_radnika)

        rezultati.append({
            "radnici": broj_radnika,
            "vrijeme": vrijeme
        })

    osnovno_vrijeme = rezultati[0]["vrijeme"]

    print("\nREZULTATI DASK SKALIRANJA")
    print("-" * 45)

    for rezultat in rezultati:
        ubrzanje = osnovno_vrijeme / rezultat["vrijeme"]
        rezultat["ubrzanje"] = ubrzanje

        print(
            f"Radnici: {rezultat['radnici']} | "
            f"Vrijeme: {rezultat['vrijeme']:.4f} s | "
            f"Ubrzanje: {ubrzanje:.2f}x"
        )

    with open("rezultati.json", "w", encoding="utf-8") as fajl:
        json.dump(rezultati, fajl, indent=4)

    # Amdahlov zakon
    procjene = []

    for rezultat in rezultati[1:]:
        n = rezultat["radnici"]
        s = rezultat["ubrzanje"]
        p = (1 - 1 / s) / (1 - 1 / n)
        procjene.append(p)

    prosjecni_p = sum(procjene) / len(procjene)
    maksimalno_ubrzanje = 1 / (1 - prosjecni_p)

    print("\nAMDahlov zakon")
    print(f"Procijenjeni paralelni dio: {prosjecni_p:.2%}")
    print(f"Teorijsko maksimalno ubrzanje: {maksimalno_ubrzanje:.2f}x")


if __name__ == "__main__":
    main()
