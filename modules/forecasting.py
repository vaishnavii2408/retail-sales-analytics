from statsmodels.tsa.arima.model import ARIMA

def train_arima(series):
    model = ARIMA(series, order=(1,1,1))
    return model.fit()

def forecast_sales(model_fit, steps=30):
    return model_fit.forecast(steps)
