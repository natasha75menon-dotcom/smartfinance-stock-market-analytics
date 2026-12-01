
import streamlit as st
import pandas as pd
import numpy as np
from snowflake.snowpark import Session


# =====================================================
# 1. PAGE CONFIGURATION AND SNOWFLAKE CONNECTION
# =====================================================

st.set_page_config(
    page_title="SmartFinance Dashboard",
    page_icon="📈",
    layout="wide"
)


@st.cache_resource
def create_snowflake_session():
    """Create and cache a connection to Snowflake."""

    snowflake_config = st.secrets["connections"]["snowflake"]

    connection_parameters = {
        "account": snowflake_config["account"],
        "user": snowflake_config["user"],
        "password": snowflake_config["password"],
        "role": snowflake_config["role"],
        "warehouse": snowflake_config["warehouse"],
        "database": snowflake_config["database"],
        "schema": snowflake_config["schema"],
    }

    return Session.builder.configs(connection_parameters).create()


try:
    session = create_snowflake_session()
    st.success("Connected to Snowflake successfully!")

except Exception as e:
    st.error(f"Snowflake connection failed: {e}")
    st.stop()


DATABASE = "SMARTFINANCE_DB.FINANCE_SCHEMA"


# =====================================================
# 2. DASHBOARD HEADER
# =====================================================

st.title("📈 SmartFinance")
st.subheader("Stock Market and Foreign Exchange Analytics")

st.markdown("""
An interactive financial analytics dashboard powered by
**Snowflake, SQL, Python, Snowpark and Machine Learning**.
""")


# =====================================================
# 3. PROJECT OVERVIEW
# =====================================================

stock_count = session.sql(f"""
    SELECT COUNT(*) AS TOTAL
    FROM {DATABASE}.STOCK_ANALYTICS
""").to_pandas().iloc[0, 0]

forex_count = session.sql(f"""
    SELECT COUNT(*) AS TOTAL
    FROM {DATABASE}.FOREX_RATES_CLEAN
""").to_pandas().iloc[0, 0]

model_count = session.sql(f"""
    SELECT COUNT(*) AS TOTAL
    FROM {DATABASE}.ML_MODEL_RESULTS
""").to_pandas().iloc[0, 0]

st.divider()
st.header("📊 Project Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Stock Records", f"{stock_count:,}")
col2.metric("Forex Records", f"{forex_count:,}")
col3.metric("ML Models Evaluated", f"{model_count:,}")


# =====================================================
# 4. DATE RANGE FILTER
# =====================================================

st.divider()
st.header("📅 Select Analysis Period")

date_limits = session.sql(f"""
    SELECT
        MIN(TRADE_DATE) AS START_DATE,
        MAX(TRADE_DATE) AS END_DATE
    FROM {DATABASE}.STOCK_ANALYTICS
""").to_pandas()

if (
    date_limits.empty
    or pd.isna(date_limits["START_DATE"].iloc[0])
    or pd.isna(date_limits["END_DATE"].iloc[0])
):
    st.warning("No stock date information is available.")
    st.stop()

min_date = pd.to_datetime(
    date_limits["START_DATE"].iloc[0]
).date()

max_date = pd.to_datetime(
    date_limits["END_DATE"].iloc[0]
).date()

date_range = st.date_input(
    "Choose the date range for your analysis",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, (tuple, list)):
    if len(date_range) == 2:
        start_date, end_date = date_range
    elif len(date_range) == 1:
        start_date = end_date = date_range[0]
    else:
        start_date, end_date = min_date, max_date
else:
    start_date = end_date = date_range

st.caption(
    f"Showing data from {start_date} to {end_date}"
)


# =====================================================
# 5. STOCK MARKET ANALYSIS
# =====================================================

st.divider()
st.header("📈 Stock Market Analysis")

selected_stock = st.selectbox(
    "Select Company",
    ["AAPL", "MSFT", "NVDA"]
)

stock_data = session.sql(f"""
    SELECT
        TRADE_DATE,
        SYMBOL,
        COMPANY,
        CLOSE_PRICE,
        DAILY_RETURN_PERCENT
    FROM {DATABASE}.STOCK_ANALYTICS
    WHERE SYMBOL = '{selected_stock}'
      AND TRADE_DATE BETWEEN '{start_date}' AND '{end_date}'
    ORDER BY TRADE_DATE
""").to_pandas()

if not stock_data.empty:

    stock_data["TRADE_DATE"] = pd.to_datetime(
        stock_data["TRADE_DATE"]
    )

    stock_data["CLOSE_PRICE"] = pd.to_numeric(
        stock_data["CLOSE_PRICE"]
    )

    stock_data["DAILY_RETURN_PERCENT"] = pd.to_numeric(
        stock_data["DAILY_RETURN_PERCENT"]
    )

    st.subheader(f"{selected_stock} Closing Price")

    price_chart = stock_data.set_index(
        "TRADE_DATE"
    )[["CLOSE_PRICE"]]

    st.line_chart(price_chart)

    st.subheader(f"{selected_stock} Daily Returns (%)")

    returns_chart = stock_data.set_index(
        "TRADE_DATE"
    )[["DAILY_RETURN_PERCENT"]]

    st.bar_chart(returns_chart)

    with st.expander("View Stock Data"):
        st.dataframe(
            stock_data,
            use_container_width=True
        )

else:
    st.warning(
        "No stock records found for the selected company and date range."
    )


# =====================================================
# 6. STOCK VOLATILITY ANALYSIS
# =====================================================

st.divider()
st.header("📉 Stock Volatility Analysis")

st.markdown("""
Volatility measures how much a stock's daily returns fluctuate.
Higher volatility indicates greater variation in daily returns.
""")

volatility_data = session.sql(f"""
    SELECT
        SYMBOL,
        COUNT(DAILY_RETURN_PERCENT) AS OBSERVATIONS,
        ROUND(
            AVG(DAILY_RETURN_PERCENT), 4
        ) AS AVG_DAILY_RETURN,
        ROUND(
            STDDEV_SAMP(DAILY_RETURN_PERCENT), 4
        ) AS DAILY_VOLATILITY,
        ROUND(
            STDDEV_SAMP(DAILY_RETURN_PERCENT) * SQRT(252), 4
        ) AS ANNUAL_VOLATILITY
    FROM {DATABASE}.STOCK_ANALYTICS
    WHERE TRADE_DATE BETWEEN '{start_date}' AND '{end_date}'
      AND DAILY_RETURN_PERCENT IS NOT NULL
    GROUP BY SYMBOL
    ORDER BY ANNUAL_VOLATILITY DESC
""").to_pandas()

if not volatility_data.empty:

    for column in [
        "AVG_DAILY_RETURN",
        "DAILY_VOLATILITY",
        "ANNUAL_VOLATILITY"
    ]:
        volatility_data[column] = pd.to_numeric(
            volatility_data[column]
        )

    st.subheader("Annualised Volatility Comparison")

    vol_col1, vol_col2, vol_col3 = st.columns(3)

    for col, symbol in zip(
        [vol_col1, vol_col2, vol_col3],
        ["AAPL", "MSFT", "NVDA"]
    ):
        row = volatility_data[
            volatility_data["SYMBOL"] == symbol
        ]

        if not row.empty:
            col.metric(
                f"{symbol} Annualised Volatility",
                f"{row.iloc[0]['ANNUAL_VOLATILITY']:.2f}%"
            )

    st.subheader("Volatility by Company")

    volatility_chart = volatility_data.set_index(
        "SYMBOL"
    )[["ANNUAL_VOLATILITY"]]

    st.bar_chart(volatility_chart)

    st.subheader("Volatility Results")

    st.dataframe(
        volatility_data,
        use_container_width=True
    )

    highest_volatility = volatility_data.iloc[0]

    st.info(
        f"{highest_volatility['SYMBOL']} has the highest "
        f"annualised volatility at "
        f"{highest_volatility['ANNUAL_VOLATILITY']:.2f}%."
    )

else:
    st.warning("No volatility data available.")


# =====================================================
# 7. FOREIGN EXCHANGE ANALYSIS
# =====================================================

st.divider()
st.header("💱 Foreign Exchange Analysis")

currency_pairs = {
    "EUR / INR": ("EUR", "INR"),
    "EUR / USD": ("EUR", "USD"),
    "USD / INR": ("USD", "INR")
}

selected_pair = st.selectbox(
    "Select Currency Pair",
    list(currency_pairs.keys())
)

base_currency, quote_currency = currency_pairs[
    selected_pair
]

forex_data = session.sql(f"""
    SELECT
        RATE_DATE,
        BASE_CURRENCY,
        QUOTE_CURRENCY,
        EXCHANGE_RATE
    FROM {DATABASE}.FOREX_RATES_CLEAN
    WHERE BASE_CURRENCY = '{base_currency}'
      AND QUOTE_CURRENCY = '{quote_currency}'
      AND RATE_DATE BETWEEN '{start_date}' AND '{end_date}'
    ORDER BY RATE_DATE
""").to_pandas()

if not forex_data.empty:

    forex_data["RATE_DATE"] = pd.to_datetime(
        forex_data["RATE_DATE"]
    )

    forex_data["EXCHANGE_RATE"] = pd.to_numeric(
        forex_data["EXCHANGE_RATE"]
    )

    st.subheader(
        f"{selected_pair} Exchange Rate History"
    )

    forex_chart = forex_data.set_index(
        "RATE_DATE"
    )[["EXCHANGE_RATE"]]

    st.line_chart(forex_chart)

    latest_rate = forex_data.iloc[-1]["EXCHANGE_RATE"]

    st.metric(
        f"Latest {selected_pair} Exchange Rate",
        f"{latest_rate:.4f}"
    )

    with st.expander("View Forex Data"):
        st.dataframe(
            forex_data,
            use_container_width=True
        )

else:
    st.warning(
        "No forex records found for the selected currency pair and date range."
    )


# =====================================================
# 8. MACHINE LEARNING PERFORMANCE
# =====================================================

st.divider()
st.header("🤖 Machine Learning Performance")

ml_results = session.sql(f"""
    SELECT
        SYMBOL,
        MAE,
        RMSE,
        R2_SCORE,
        MODEL_NAME,
        EVALUATION_DATE
    FROM {DATABASE}.ML_MODEL_RESULTS
    ORDER BY SYMBOL
""").to_pandas()

if not ml_results.empty:

    for column in ["MAE", "RMSE", "R2_SCORE"]:
        ml_results[column] = pd.to_numeric(
            ml_results[column]
        )

    st.subheader("Regression Model Evaluation")

    st.dataframe(
        ml_results,
        use_container_width=True
    )

    st.subheader("R² Score Comparison")

    model_chart = ml_results.set_index(
        "SYMBOL"
    )[["R2_SCORE"]]

    st.bar_chart(model_chart)

    best_model = ml_results.loc[
        ml_results["R2_SCORE"].idxmax()
    ]

    st.success(
        f"Best performing stock model: {best_model['SYMBOL']} "
        f"with an R² score of {best_model['R2_SCORE']:.4f}."
    )

else:
    st.warning("No machine-learning results available.")


# =====================================================
# 9. PROJECT METHODOLOGY
# =====================================================

st.divider()
st.header("🔍 Project Methodology")

st.markdown("""
SmartFinance follows an end-to-end financial data analytics
workflow, from data extraction to interactive visualisation
and machine-learning evaluation.
""")

methodology = [
    {
        "Stage": "1. Data Extraction",
        "Description": (
            "Historical stock prices were collected using the "
            "Twelve Data API. Foreign exchange rates were collected "
            "using the Frankfurter API."
        )
    },
    {
        "Stage": "2. Data Storage",
        "Description": (
            "Raw stock and foreign exchange datasets were uploaded "
            "and stored in Snowflake."
        )
    },
    {
        "Stage": "3. Data Cleaning",
        "Description": (
            "Snowpark and SQL were used to clean, validate and "
            "prepare the financial datasets."
        )
    },
    {
        "Stage": "4. SQL Analysis",
        "Description": (
            "SQL queries were used to calculate daily stock returns, "
            "volatility and foreign exchange movements."
        )
    },
    {
        "Stage": "5. Machine Learning",
        "Description": (
            "Linear Regression models were trained and evaluated "
            "for AAPL, MSFT and NVDA."
        )
    },
    {
        "Stage": "6. Visualisation",
        "Description": (
            "Streamlit was used to create an interactive dashboard "
            "connected to Snowflake."
        )
    }
]

st.table(pd.DataFrame(methodology))


# =====================================================
# 10. KEY FINANCIAL INSIGHTS
# =====================================================

st.divider()
st.header("💡 Key Financial Insights")

if not volatility_data.empty:

    highest = volatility_data.iloc[0]
    lowest = volatility_data.iloc[-1]

    insight_col1, insight_col2 = st.columns(2)

    insight_col1.metric(
        "Highest Volatility",
        highest["SYMBOL"],
        f"{highest['ANNUAL_VOLATILITY']:.2f}% annualised"
    )

    insight_col2.metric(
        "Lowest Volatility",
        lowest["SYMBOL"],
        f"{lowest['ANNUAL_VOLATILITY']:.2f}% annualised"
    )

    st.markdown(f"""
    - **Highest volatility:** {highest['SYMBOL']} recorded
      the highest annualised volatility in the selected period.
    - **Lowest volatility:** {lowest['SYMBOL']} recorded
      the lowest annualised volatility in the selected period.
    - **Risk interpretation:** Higher historical volatility
      indicates greater fluctuations in daily returns. It does
      not necessarily mean a stock will perform worse.
    """)

if not ml_results.empty:

    best = ml_results.loc[
        ml_results["R2_SCORE"].idxmax()
    ]

    st.markdown(f"""
    **Machine Learning Finding**

    The best R² score among the three evaluated stock models
    belongs to **{best['SYMBOL']}**, with an R² score of
    **{best['R2_SCORE']:.4f}**.

    R² measures how much of the variation in the test target
    is explained by the model. It does not guarantee future
    prediction accuracy.
    """)


# =====================================================
# 11. DATA SOURCES
# =====================================================

st.divider()
st.header("🌐 Data Sources")

st.markdown("""
| Data | Source | Purpose |
|---|---|---|
| Historical stock prices | Twelve Data API | AAPL, MSFT and NVDA |
| Foreign exchange rates | Frankfurter API | EUR/INR, EUR/USD and USD/INR |
| Data warehouse | Snowflake | Storage and SQL analysis |
| Dashboard | Streamlit | Interactive visualisation |
""")

st.markdown("""
**Source documentation:**

- [Twelve Data API](https://twelvedata.com/docs)
- [Frankfurter API](https://frankfurter.dev/)
- [Snowflake Documentation](https://docs.snowflake.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
""")


# =====================================================
# 12. PROJECT CONCLUSION
# =====================================================

st.divider()
st.header("🎯 Project Conclusion")

st.markdown("""
SmartFinance demonstrates how cloud data warehousing,
financial analytics and machine learning can be combined
to support data-driven financial analysis.

The project brings together historical stock prices,
foreign exchange rates, SQL-based analysis, volatility
calculations and regression model evaluation in one
interactive dashboard.

The dashboard enables users to explore financial data
over different periods, compare companies and currency
pairs, and review machine-learning performance.

Historical results are useful for understanding past
market behaviour, but they should not be treated as
guarantees of future performance.
""")


# =====================================================
# 13. PROJECT TECHNOLOGIES
# =====================================================

st.divider()
st.header("🛠️ Technologies Used")

tech_col1, tech_col2, tech_col3 = st.columns(3)

tech_col1.markdown("""
**Data and Storage**
- Twelve Data API
- Frankfurter API
- Snowflake
""")

tech_col2.markdown("""
**Analytics**
- SQL
- Python
- Snowpark
- Pandas
""")

tech_col3.markdown("""
**Visualisation and ML**
- Streamlit
- Linear Regression
- MAE
- RMSE
- R² Score
""")

st.caption(
    "SmartFinance | Financial Analytics Project | 2026"
)
