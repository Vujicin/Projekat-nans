import matplotlib.pyplot as plt
import pandas as pd

from src.data_loading import load
#from data_loading import load       #kad se pokrece odavde


pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)


def check_basic(df):
    print("Dimenzije:", df.shape)
    print("\nTipovi:\n", df.dtypes)
    print("\nNedostaje po koloni:\n", df.isnull().sum())
    print("Prazni redovi:", df.isnull().all(axis=1).sum())


def check_duplicates(df):
    print("\nIsti redovi:", df.duplicated().sum())
    print("Isti id:", df.duplicated(subset=["id"]).sum())
    print("Ista pesma:", df.duplicated(subset=["name", "artists"]).sum())


def check_values(df):
    print("\nStatistika:\n", df.describe().T)

    for col in df.columns:
        s = df[col]
        print(f"\n--- {col} ({s.dtype}) ---")
        print("različitih:", s.nunique())

        if pd.api.types.is_numeric_dtype(s):
            print("min:", s.min(), "| max:", s.max())
            print("nula:", (s == 0).sum(), "| negativnih:", (s < 0).sum())
        else:
            text = s.astype(str).str.strip()
            print("praznih:", text.isin(["", "[]"]).sum())
            print("primeri:", s.head(3).tolist())


def plot_histograms(df):
    df["popularity"].hist(bins=50)
    plt.xlabel("popularity")
    plt.ylabel("broj pesama")
    plt.show()

    df.select_dtypes("number").hist(bins=50, figsize=(16, 12))
    plt.tight_layout()
    plt.show()


def run_eda(df):
    check_basic(df)
    check_duplicates(df)
    check_values(df)
    plot_histograms(df)

def run_eda_g(df):
        check_basic(df)
        check_values(df)
        plot_histograms(df)


if __name__ == "__main__":
    run_eda(load("data/data.csv"))