import pandas as pd

def mark_holidays(df):
    holidays = ['2022-01-01','2022-12-25','2022-10-24']
    df['Holiday'] = df.index.isin(pd.to_datetime(holidays))
    return df

def holiday_impact(df):
    return df[df['Holiday']==True]['Sales'].mean(), df[df['Holiday']==False]['Sales'].mean()
