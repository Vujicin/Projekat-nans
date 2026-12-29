from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np
from config import *

def rmse(y,y_p):
    return np.sqrt(mean_squared_error(y,y_p))

def mae(y,y_p):
    return mean_absolute_error(y,y_p)

def r2_adj(y,y_p,p=FEATURES):
    n=len(y)
    p=len(p)
    return 1-(1-r2_score(y,y_p)*(n-1)/(n-p-1))