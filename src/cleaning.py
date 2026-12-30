from src.data_loading import load

MIN_DURATION_MS = 30_000

def clean(df):
    print("\nPočetno:", len(df))

    df = df[df["tempo"] > 0]
    print("Posle tempo = 0:", len(df))

    df = (df.sort_values("popularity", ascending=False)
            .drop_duplicates(subset=["name", "artists"])
            .sort_index())
    print("Posle duplikata:", len(df))

    return df.reset_index(drop=True)

if __name__ == "__main__":
    clean(load("data/data.csv"))