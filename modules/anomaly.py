import numpy as np

def detect_anomalies(series):
    mean, std = np.mean(series), np.std(series)
    return series[series > mean + 2*std]
