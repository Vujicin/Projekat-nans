from src.data_loading import *
from src.eda import *
from src.cleaning import *
from src.split import *
from src.collinearity import *

if __name__=="__main__":

    #eda
    df=load("data/data.csv")
    df_genres=load("data/data_w_genres.csv")
    #run_eda(df)
    df=clean(df)

    print_corr(df)
    vif_rez = vif(df)
    print(vif_rez)

    #energy je bas povezana

    train, val, test=split(df)

    '''
    short = df[df["duration_ms"] < 30_000]
    print(len(short))
    print(short[["name", "artists", "duration_ms", "popularity"]].head(30))
    '''   