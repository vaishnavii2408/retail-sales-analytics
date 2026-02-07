import pmdarima as pm

def train_auto_arima(series):
    return pm.auto_arima(series, seasonal=True, m=7)

def auto_arima_forecast(model, steps=30):
    return model.predict(n_periods=steps)
