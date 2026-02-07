import pandas as pd

def load_data(file):
    df = pd.read_csv(file)
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values('Date')
    df.set_index('Date', inplace=True)
    return df

def add_rolling_stats(df):
    df['Rolling_Mean'] = df['Sales'].rolling(7).mean()
    df['Rolling_Std'] = df['Sales'].rolling(7).std()
    return df
