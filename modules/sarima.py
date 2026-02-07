from statsmodels.tsa.statespace.sarimax import SARIMAX

def train_sarima(series):
    model = SARIMAX(series, order=(1,1,1), seasonal_order=(1,1,1,7))
    return model.fit(disp=False)

def sarima_forecast(model_fit, steps=30):
    return model_fit.forecast(steps)
