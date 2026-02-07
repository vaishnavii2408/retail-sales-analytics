import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

def plot_acf_pacf(series):
    fig1 = plt.figure()
    plot_acf(series, ax=plt.gca(), lags=30)

    fig2 = plt.figure()
    plot_pacf(series, ax=plt.gca(), lags=30)

    return fig1, fig2
