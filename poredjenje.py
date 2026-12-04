import time
import glob
import pandas as pd
import dask.dataframe as dd
from dask.distributed import Client


def main():
    fajlovi = glob.glob("podaci/*.parquet")

    # Pandas
    start = time.perf_counter()
    df = pd.concat([pd.read_parquet(f) for f in fajlovi])
    pandas_rezultat = df.groupby("zemlja")["iznos"].mean()
    pandas_vrijeme = time.perf_counter() - start

    print("\nPANDAS REZULTAT:")
    print(pandas_rezultat)
    print(f"Pandas vrijeme: {pandas_vrijeme:.4f} sekundi")

    # Dask
    with Client(n_workers=2, threads_per_worker=1) as client:
        start = time.perf_counter()
        dask_df = dd.read_parquet("podaci/*.parquet")
        dask_rezultat = dask_df.groupby("zemlja")["iznos"].mean().compute()
        dask_vrijeme = time.perf_counter() - start

        print("\nDASK REZULTAT:")
        print(dask_rezultat)
        print(f"Dask vrijeme: {dask_vrijeme:.4f} sekundi")

        print("\nPOREĐENJE:")
        print(f"Pandas: {pandas_vrijeme:.4f} s")
        print(f"Dask: {dask_vrijeme:.4f} s")
        print(f"Odnos Pandas/Dask: {pandas_vrijeme / dask_vrijeme:.2f}x")


if __name__ == "__main__":
    main()