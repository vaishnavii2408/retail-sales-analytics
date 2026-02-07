from statsmodels.tsa.seasonal import seasonal_decompose

def decompose_series(series):
    return seasonal_decompose(series, model='additive', period=7)
