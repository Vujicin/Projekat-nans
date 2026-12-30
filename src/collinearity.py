import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sb
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.tools.tools import add_constant
from src.constants import TEXT

def correlation(df):
    df=df.drop(columns=TEXT)
    df=df.drop(columns='popularity')
    corr = df.corr()          # Pearson

    plt.figure(figsize=(12, 10))
    sb.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1)
    plt.tight_layout()
    plt.show()

def print_corr(df,limit=0.7):
        df=df.drop(columns=TEXT)
        df=df.drop(columns='popularity')
        corr = df.corr() 
        print("\nJake korelacije:")
        for i, a in enumerate(df):
            for b in df[i + 1:]:
                if abs(corr.loc[a, b]) > limit and abs(corr.loc[a,b]<1):
                    print(f"{a} - {b}: {corr.loc[a, b]:.2f}")

def vif(df):
    df=df.drop(columns=TEXT)
    X = add_constant(df)
    values = [variance_inflation_factor(X.values, i) for i in range(1, X.shape[1])]
    return pd.Series(values, index=df.columns).sort_values(ascending=False)
