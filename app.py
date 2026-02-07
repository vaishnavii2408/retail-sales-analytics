# # import streamlit as st
# # import matplotlib.pyplot as plt
# # from modules.preprocessing import load_data, add_rolling_stats
# # from modules.decomposition import decompose_series
# # from modules.stationarity import adf_test
# # from modules.forecasting import train_arima, forecast_sales
# # from modules.sarima import train_sarima, sarima_forecast
# # from modules.anomaly import detect_anomalies

# # st.title("📊 Retail Sales Analytics Platform")

# # file = st.file_uploader("Upload CSV", type=["csv"])

# # if file:
# #     df = load_data(file)
# #     df = add_rolling_stats(df)

# #     st.line_chart(df['Sales'])

# #     st.subheader("Decomposition")
# #     st.pyplot(decompose_series(df['Sales']).plot())

# #     st.subheader("Stationarity Test")
# #     adf_stat, p_val = adf_test(df['Sales'])
# #     st.write("ADF Statistic:", adf_stat)
# #     st.write("p-value:", p_val)

# #     if st.button("Run ARIMA Forecast"):
# #         model = train_arima(df['Sales'])
# #         forecast = forecast_sales(model)
# #         st.line_chart(forecast)

# #     if st.button("Run SARIMA Forecast"):
# #         model = train_sarima(df['Sales'])
# #         forecast = sarima_forecast(model)
# #         st.line_chart(forecast)

# #     st.subheader("Anomaly Detection")
# #     anomalies = detect_anomalies(df['Sales'])
# #     st.write(anomalies)


# import streamlit as st
# import matplotlib.pyplot as plt
# from modules.preprocessing import load_data, add_rolling_stats
# from modules.decomposition import decompose_series
# from modules.stationarity import adf_test
# from modules.forecasting import train_arima, forecast_sales

# # Load custom CSS
# # def load_css():
# #     with open("assets/style.css") as f:
# #         st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# # load_css()
# import os

# def load_css():
#     css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
#     if os.path.exists(css_path):
#         with open(css_path) as f:
#             st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
#     else:
#         st.warning("CSS file not found. Check assets/style.css")
# st.sidebar.title("📊 Retail Analytics System")
# menu = st.sidebar.radio("Navigation", [
#     "Overview",
#     "Trend & Seasonality",
#     "Stationarity Check",
#     "Forecasting"
# ])

# file = st.sidebar.file_uploader("Upload Sales CSV", type=["csv"])

# if file:
#     df = load_data(file)
#     df = add_rolling_stats(df)

#     if menu == "Overview":
#         st.title("📈 Sales Overview Dashboard")

#         col1, col2, col3 = st.columns(3)
#         col1.metric("Total Sales", f"{df['Sales'].sum():,.0f}")
#         col2.metric("Average Daily Sales", f"{df['Sales'].mean():,.0f}")
#         col3.metric("Max Sales", f"{df['Sales'].max():,.0f}")

#         st.line_chart(df['Sales'])

#     elif menu == "Trend & Seasonality":
#         st.title("🧩 Trend & Seasonality Analysis")
#         decomposition = decompose_series(df['Sales'])
#         st.pyplot(decomposition.plot())

#     elif menu == "Stationarity Check":
#         st.title("🧪 Stationarity Testing")
#         adf_stat, p_val = adf_test(df['Sales'])
#         st.write("ADF Statistic:", adf_stat)
#         st.write("p-value:", p_val)

#         if p_val < 0.05:
#             st.success("Data is Stationary")
#         else:
#             st.error("Data is NOT Stationary")

#     elif menu == "Forecasting":
#         st.title("🔮 Sales Forecasting")
#         if st.button("Run ARIMA Model"):
#             model = train_arima(df['Sales'])
#             forecast = forecast_sales(model)
#             st.line_chart(forecast)

# else:
#     st.title("📂 Upload a dataset from the sidebar to begin analysis")


import streamlit as st
import matplotlib.pyplot as plt
import os

from modules.preprocessing import load_data, add_rolling_stats
from modules.decomposition import decompose_series
from modules.stationarity import adf_test, difference_series
from modules.correlation import plot_acf_pacf
from modules.forecasting import train_arima, forecast_sales
from modules.sarima import train_sarima, sarima_forecast
from modules.anomaly import detect_anomalies

# ---------- LOAD CSS SAFELY ----------
def load_css():
    css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# ---------- SIDEBAR ----------
st.sidebar.title("📊 Retail Analytics System")

menu = st.sidebar.radio("Navigation", [
    "Overview",
    "Trend & Seasonality",
    "Stationarity & Noise",
    "ACF / PACF Analysis",
    "Forecasting (ARIMA)",
    "Forecasting (SARIMA)",
    "Anomaly Detection"
])

file = st.sidebar.file_uploader("Upload Sales CSV", type=["csv"])

# ---------- MAIN ----------
if file:
    df = load_data(file)
    df = add_rolling_stats(df)

    # ===== OVERVIEW =====
    if menu == "Overview":
        st.title("📈 Sales Overview Dashboard")
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Sales", f"{df['Sales'].sum():,.0f}")
        col2.metric("Average Daily Sales", f"{df['Sales'].mean():,.0f}")
        col3.metric("Max Sales", f"{df['Sales'].max():,.0f}")
        st.line_chart(df['Sales'])

    # ===== TREND & SEASONALITY =====
    elif menu == "Trend & Seasonality":
        st.title("🧩 Decomposition Analysis")
        decomposition = decompose_series(df['Sales'])
        st.pyplot(decomposition.plot())

    # ===== STATIONARITY & NOISE =====
    elif menu == "Stationarity & Noise":
        st.title("🧪 Stationarity Test & Noise Analysis")

        adf_stat, p_val = adf_test(df['Sales'])
        st.write("ADF Statistic:", adf_stat)
        st.write("p-value:", p_val)

        if p_val < 0.05:
            st.success("Data is Stationary")
        else:
            st.error("Data is NOT Stationary")

        if st.button("Apply Differencing"):
            diff = difference_series(df['Sales'])
            st.line_chart(diff)

            st.subheader("Residual Noise Distribution")
            decomposition = decompose_series(df['Sales'])
            fig, ax = plt.subplots()
            ax.hist(decomposition.resid.dropna(), bins=30)
            st.pyplot(fig)

    # ===== ACF PACF =====
    elif menu == "ACF / PACF Analysis":
        st.title("📌 Correlation Analysis")
        fig_acf, fig_pacf = plot_acf_pacf(df['Sales'])
        st.pyplot(fig_acf)
        st.pyplot(fig_pacf)

    # ===== ARIMA =====
    elif menu == "Forecasting (ARIMA)":
        st.title("🔮 ARIMA Forecast")
        if st.button("Run ARIMA"):
            model = train_arima(df['Sales'])
            forecast = forecast_sales(model)
            st.line_chart(forecast)

    # ===== SARIMA =====
    elif menu == "Forecasting (SARIMA)":
        st.title("📊 SARIMA Seasonal Forecast")
        if st.button("Run SARIMA"):
            model = train_sarima(df['Sales'])
            forecast = sarima_forecast(model)
            st.line_chart(forecast)

    # ===== ANOMALIES =====
    elif menu == "Anomaly Detection":
        st.title("🚨 Sales Anomaly Detection")
        anomalies = detect_anomalies(df['Sales'])
        st.write("Detected Anomalies:")
        st.write(anomalies)

else:
    st.title("📂 Upload dataset from sidebar to start")
