from statsmodels.tsa.stattools import adfuller

def adf_test(series):
    result = adfuller(series.dropna())
    return result[0], result[1]

def difference_series(series):
    return series.diff().dropna()
