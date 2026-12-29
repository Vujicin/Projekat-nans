import pandas as pd

def load(putanja):
    df=pd.read_csv(putanja)
    return df