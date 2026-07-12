from csv_handler import read
from sklearn.linear_model import LinearRegression
import numpy as np
def predict_next():
    d=read()
    if len(d)<2:return "Need at least 2 records"
    X=np.arange(1,len(d)+1).reshape(-1,1)
    y=np.array([float(i["Units"]) for i in d])
    model=LinearRegression().fit(X,y)
    return round(model.predict([[len(d)+1]])[0],2)
