# SmartFinance – Stock Market and Foreign Exchange Analytics

## 1. Project Overview

SmartFinance is an individual data analytics project developed as part of MADSC102 – Unlocking the Power of Big Data at EU Business School Munich.

The project uses Snowflake as its primary cloud data platform to analyse historical stock market prices and foreign exchange rates. It integrates API-based data extraction, data cleaning, SQL analytics, machine learning and an interactive Streamlit dashboard.

The objective is to demonstrate an end-to-end financial analytics workflow, from collecting and preparing data to generating insights and presenting results.

## 2. Project Objectives

- Analyse historical stock prices of Apple, Microsoft and NVIDIA.
- Examine foreign exchange movements across three currency pairs.
- Extract financial data using public APIs.
- Clean and prepare datasets using Snowflake and Snowpark.
- Store raw and cleaned datasets in Snowflake tables.
- Perform analytical queries using SQL.
- Calculate stock returns and annualised volatility.
- Develop and evaluate Linear Regression models.
- Create an interactive financial analytics dashboard.
- Implement scheduled analytics refresh using Snowflake Tasks.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Snowflake | Cloud data warehouse and data storage |
| Snowpark Python | Data cleaning and preparation |
| SQL | Data transformation and financial analysis |
| Python | API extraction and data processing |
| Pandas | Data manipulation |
| Streamlit | Interactive dashboard |
| Twelve Data API | Historical stock market data |
| Frankfurter API | Historical foreign exchange data |
| Snowflake Tasks | Scheduled analytics refresh |
| Linear Regression | Machine learning and prediction |

## 4. Data Sources

### 4.1 Stock Market Data

**Source:** Twelve Data API

Companies analysed:

- Apple (AAPL)
- Microsoft (MSFT)
- NVIDIA (NVDA)

The stock dataset contains historical market information, including trading dates, opening prices, highest prices, lowest prices, closing prices and trading volumes.

### 4.2 Foreign Exchange Data

**Source:** Frankfurter API

Currency pairs analysed:

- EUR/INR
- EUR/USD
- USD/INR

The foreign exchange dataset contains historical exchange rates for the selected currency pairs.

## 5. Data Coverage

| Metric | Value |
|---|---:|
| Stock symbols analysed | 3 |
| Raw stock records | 1,500 |
| Stock returns records | 1,497 |
| Raw foreign exchange records | 2,194 |
| Regression models evaluated | 3 |
| Historical data period | December 2024 – November 2026 |

## 6. Project Workflow

The project follows an end-to-end data analytics workflow:

1. **Data Extraction:** Python scripts retrieve historical stock and foreign exchange data from Twelve Data and Frankfurter APIs.
2. **Raw Data Preparation:** Extracted datasets are saved as CSV files.
3. **Data Ingestion:** Raw datasets are loaded into Snowflake database tables.
4. **Data Cleaning:** Snowpark Python is used to inspect, clean and prepare the datasets.
5. **Data Storage:** Raw and cleaned financial datasets are stored in Snowflake.
6. **SQL Analytics:** SQL queries are used to explore datasets and analyse financial information.
7. **Notebook Analysis:** Snowpark notebook operations are used for data exploration, preparation, analysis and machine learning.
8. **Machine Learning:** Linear Regression models are trained and evaluated for the three selected stocks.
9. **Dashboard Development:** Streamlit is used to create an interactive financial analytics dashboard within Snowflake.
10. **Automation:** A Snowflake Task schedules the refresh of selected stock analytics tables.

## API Ingestion Implementation and Platform Limitation

The project uses the Twelve Data API for historical stock market data and the Frankfurter API for foreign exchange data.

API extraction was performed using the Python scripts `scripts/extract_stocks.py` and `scripts/extract_forex.py`. The resulting datasets were subsequently loaded into Snowflake.

Direct API ingestion from within Snowflake was investigated using Snowflake External Access Integrations. However, the Snowflake trial account used for this project returned the error: "External access is not supported for trial accounts." Consequently, direct API requests from Snowflake could not be completed using this method.

To continue the project within the available platform limitations, the extracted datasets were loaded into Snowflake. Data storage, cleaning, preparation, SQL analysis, Snowpark notebook analysis, machine learning and the Streamlit dashboard were implemented in Snowflake.

This limitation is disclosed to provide a clear and accurate description of the project's implementation.

## 7. Snowflake Database Structure

**Database:** `SMARTFINANCE_DB`

**Schema:** `FINANCE_SCHEMA`

**Warehouse:** `SMARTFINANCE_WH`

The project uses the following tables:

| Table | Description |
|---|---|
| STOCK_PRICES_RAW | Raw historical stock price data |
| STOCK_PRICES_CLEAN | Cleaned stock price data |
| STOCK_RETURNS | Calculated daily stock returns |
| STOCK_ANALYTICS | Stock performance and volatility analysis |
| FOREX_RATES_RAW | Raw foreign exchange data |
| FOREX_RATES_CLEAN | Cleaned foreign exchange data |
| FOREX_ANALYSIS | Foreign exchange analysis |
| ML_DATASET | Prepared dataset for machine learning |
| ML_MODEL_RESULTS | Model evaluation results |

## 8. SQL Analysis

SQL is used to validate the datasets and perform analytical operations.

The project includes queries for:

- Counting stock and foreign exchange records.
- Summarising stock data by company and symbol.
- Examining foreign exchange records by currency pair.
- Analysing stock returns and volatility through prepared analytical tables.

The SQL scripts are available in the `sql/` directory.

## 9. Notebook Analysis

The Snowpark notebook, `SMARTFINANCE_CLEANING.ipynb`, contains the main data preparation and analytical workflow.

It covers:

- Loading and exploring financial datasets.
- Inspecting data quality and missing values.
- Cleaning and preparing stock and foreign exchange data.
- Calculating stock returns.
- Analysing historical volatility.
- Preparing machine learning features.
- Training and evaluating Linear Regression models.
- Visualising analytical results.

## 10. Machine Learning

Linear Regression models were developed for:

- Apple (AAPL)
- Microsoft (MSFT)
- NVIDIA (NVDA)

The models were evaluated using three performance metrics:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

### Model Evaluation Results

| Stock | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| AAPL | 3.8066 | 5.2939 | 0.8764 |
| MSFT | 7.2431 | 10.4644 | 0.9484 |
| NVDA | 4.7836 | 6.8725 | 0.9142 |

Microsoft achieved the highest R² score among the three evaluated models.

These results represent model performance on the project's evaluation dataset and do not guarantee future stock-price predictions.

## 11. Automated Data Pipeline

The project includes a Snowflake stored procedure named:

`REFRESH_SMARTFINANCE_ANALYTICS()`

A scheduled Snowflake Task named:

`SMARTFINANCE_DAILY_REFRESH`

was configured to execute the stored procedure daily.

The procedure refreshes selected derived stock analytics tables using the cleaned stock price data.

**Note:** This scheduled task refreshes analytical tables. It does not independently retrieve new API data or automatically retrain the machine learning models.

## 12. Streamlit Dashboard

An interactive Streamlit dashboard has been deployed within Snowflake.

**Dashboard:** SmartFinance Dashboard

The dashboard includes:

- Project overview and key performance indicators.
- Historical date-range filtering.
- Stock price analysis.
- Daily stock returns analysis.
- Annualised volatility comparison.
- Foreign exchange rate analysis.
- Machine learning performance evaluation.
- Key financial insights and conclusions.

The dashboard provides an interactive way to explore the financial datasets and analytical results.

**Snowflake Dashboard Link:**

https://app.snowflake.com/streamlit/azcxbae/ge09134/#/apps/lrxs5e5pc53wobpajsvk

Access depends on the viewer having the appropriate permissions in the Snowflake account.

## 13. Key Financial Findings

- NVIDIA recorded the highest annualised historical volatility in the displayed analysis, at approximately 51.10%.
- Microsoft achieved the highest R² score among the three Linear Regression models.
- The project demonstrates how historical financial data can be transformed into meaningful analytical insights.
- Foreign exchange analysis provides an additional perspective on movements across the selected currency pairs.

Historical volatility and model performance describe past data and do not guarantee future financial outcomes.

## 14. Repository Structure

```text
smartfinance-project/
│
├── dashboard/
│   └── streamlit_app.py
│
├── data/
│   ├── stock_prices_raw.csv
│   └── forex_rates_raw.csv
│
├── notebooks/
│   └── SMARTFINANCE_CLEANING.ipynb
│
├── scripts/
│   ├── extract_stocks.py
│   ├── extract_forex.py
│   └── test_apis.py
│
├── sql/
│   ├── SmartFinance_Database_Setup.sql
│   ├── data_validation_and_overview.sql
│   └── snowflake_automation.sql
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 15. Data Security

API keys, Snowflake passwords and other sensitive credentials are stored separately and are not intended to be included in the public GitHub repository.

The `.env` and `.streamlit/secrets.toml` files are excluded through `.gitignore`.

## 16. Project Conclusion

SmartFinance demonstrates the application of cloud data warehousing, API-based data extraction, Snowpark data preparation, SQL analytics, machine learning and interactive visualisation in a financial analytics project.

By integrating these technologies within Snowflake, the project provides an end-to-end approach to exploring stock market performance and foreign exchange movements.

The project also demonstrates the potential of automated analytical refresh and machine learning in supporting data-driven financial analysis.

---

**Course:** MADSC102 – Unlocking the Power of Big Data  
**Institution:** EU Business School Munich  
**Term:** Term 1  
**Lecturer:** Hachem Sfar  
**Project:** SmartFinance – Stock Market and Foreign Exchange Analytics