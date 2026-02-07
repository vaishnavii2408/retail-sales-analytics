from prophet import Prophet

def train_prophet(df):
    prophet_df = df.reset_index().rename(columns={"Date":"ds","Sales":"y"})
    model = Prophet()
    model.fit(prophet_df)
    return model

def prophet_forecast(model, periods=30):
    future = model.make_future_dataframe(periods=periods)
    return model.predict(future)
