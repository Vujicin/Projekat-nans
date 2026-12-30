from sklearn.model_selection import train_test_split
from src.constants import SEED

def split(df, seed=SEED):
    train, temp = train_test_split(df, test_size=0.4, shuffle=True, random_state=seed)
    val, test = train_test_split(temp, test_size=0.5, shuffle=True, random_state=seed)
    return train, val, test