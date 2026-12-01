# SmartFinance – Stock Market and Foreign Exchange Analytics

## Project Overview

SmartFinance is an interactive financial analytics project developed using Snowflake, Python, SQL, Snowpark and Streamlit.

The project analyses historical stock market prices and foreign exchange rates to identify financial trends, calculate stock returns and volatility, and evaluate machine-learning regression models.

## Project Objectives

- Analyse historical stock prices of Apple, Microsoft and NVIDIA.
- Examine foreign exchange movements across three currency pairs.
- Clean and prepare financial datasets using Snowflake and Snowpark.
- Perform financial analysis using SQL.
- Calculate daily stock returns and annualised volatility.
- Develop Linear Regression models and evaluate their performance.
- Build an interactive Streamlit dashboard.

## Technologies Used

| Technology | Purpose |
|---|---|
| Snowflake | Cloud data warehouse |
| Snowpark | Data cleaning and preparation |
| SQL | Data analysis and transformations |
| Python | Data processing and machine learning |
| Pandas | Data manipulation |
| Streamlit | Interactive dashboard |
| Twelve Data API | Historical stock market data |
| Frankfurter API | Foreign exchange data |
| Linear Regression | Machine-learning model |

## Data Sources

### Stock Market Data
Source: Twelve Data API

Companies analysed:
- Apple (AAPL)
- Microsoft (MSFT)
- NVIDIA (NVDA)

### Foreign Exchange Data
Source: Frankfurter API

Currency pairs:
- EUR/INR
- EUR/USD
- USD/INR

## Data Coverage

- Historical period: December 2024 – November 2026
- Raw stock records collected: 1,500
- Stock analytics records displayed: 1,497
- Foreign exchange records: 2,194
- Regression models evaluated: 3

## Project Workflow

1. Extract stock and foreign exchange data through APIs.
2. Store the raw datasets in Snowflake.
3. Clean and prepare the datasets.
4. Perform SQL-based financial analysis.
5. Calculate stock returns and volatility.
6. Train and evaluate Linear Regression models.
7. Develop an interactive Streamlit dashboard.

## Dashboard Features

- Project overview and key metrics.
- Interactive historical date-range filter.
- Stock company selection.
- Closing-price visualisation.
- Daily stock returns analysis.
- Annualised volatility comparison.
- Foreign exchange rate analysis.
- Machine-learning evaluation results.
- Key financial insights and project conclusions.

## Machine Learning

Linear Regression models were developed for AAPL, MSFT and NVDA.

The models were evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

### Model Evaluation Results

| Stock | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| AAPL | 3.8066 | 5.2939 | 0.8764 |
| MSFT | 7.2431 | 10.4644 | 0.9484 |
| NVDA | 4.7836 | 6.8725 | 0.9142 |

Microsoft achieved the highest R² score among the three evaluated models.

## Key Financial Finding

NVIDIA recorded the highest annualised historical volatility in the displayed analysis, at approximately 51.10%.

Historical volatility describes past price fluctuations and does not guarantee future performance.

## Project Conclusion

SmartFinance demonstrates how cloud data warehousing, financial analytics, machine learning and interactive visualisation can be integrated into one financial analytics solution.

The project provides an interactive way to explore historical stock performance, foreign exchange movements and regression model results.

## Data and Security

API credentials and Snowflake passwords are not included in this repository. Sensitive configuration values are stored separately in environment variables.

## Author

SmartFinance – Academic Project  
EU Business School Munich  
Academic Year 2026/27