import pandas as pd
def load_data(path):
    data=pd.read_csv(path)
    if data.empty: raise ValueError("Empty CSV")
    if 'hour' not in data.columns or 'load' not in data.columns:
        raise ValueError("Required columns missing")
    data['load']=pd.to_numeric(data['load'],errors='coerce')
    return data.dropna()
