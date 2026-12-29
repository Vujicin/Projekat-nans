from src.data_loading import *

if __name__=="__main__":
    df=load("data/data.csv")
    print(df.head())