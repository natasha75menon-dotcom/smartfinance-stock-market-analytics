-- SmartFinance: Snowflake Analytics Automation
-- Database: SMARTFINANCE_DB
-- Schema: FINANCE_SCHEMA
-- Warehouse: SMARTFINANCE_WH

USE DATABASE SMARTFINANCE_DB;
USE SCHEMA FINANCE_SCHEMA;
USE WAREHOUSE SMARTFINANCE_WH;

-- Existing stored procedure retrieved from Snowflake using GET_DDL.

CREATE OR REPLACE PROCEDURE REFRESH_SMARTFINANCE_ANALYTICS()
RETURNS VARCHAR
LANGUAGE SQL
EXECUTE AS OWNER
AS
'
BEGIN

    -- Refresh stock returns
    CREATE OR REPLACE TABLE STOCK_RETURNS AS
    SELECT
        TRADE_DATE,
        SYMBOL,
        COMPANY,
        CLOSE_PRICE,
        LAG(CLOSE_PRICE) OVER (
            PARTITION BY SYMBOL
            ORDER BY TRADE_DATE
        ) AS PREVIOUS_CLOSE,
        ROUND(
            (
                CLOSE_PRICE -
                LAG(CLOSE_PRICE) OVER (
                    PARTITION BY SYMBOL
                    ORDER BY TRADE_DATE
                )
            ) /
            NULLIF(
                LAG(CLOSE_PRICE) OVER (
                    PARTITION BY SYMBOL
                    ORDER BY TRADE_DATE
                ), 0
            ) * 100,
            4
        ) AS DAILY_RETURN_PERCENT
    FROM STOCK_PRICES_CLEAN;

    -- Refresh stock analytics
    CREATE OR REPLACE TABLE STOCK_ANALYTICS AS
    SELECT
        TRADE_DATE,
        SYMBOL,
        COMPANY,
        CLOSE_PRICE,
        PREVIOUS_CLOSE,
        DAILY_RETURN_PERCENT
    FROM STOCK_RETURNS
    WHERE DAILY_RETURN_PERCENT IS NOT NULL;

    -- Refresh machine learning dataset
    CREATE OR REPLACE TABLE ML_DATASET AS
    SELECT
        TRADE_DATE,
        SYMBOL,
        CLOSE_PRICE AS CURRENT_CLOSE,
        LEAD(CLOSE_PRICE) OVER (
            PARTITION BY SYMBOL
            ORDER BY TRADE_DATE
        ) AS NEXT_DAY_CLOSE,
        DAILY_RETURN_PERCENT,
        PREVIOUS_CLOSE
    FROM STOCK_ANALYTICS
    QUALIFY NEXT_DAY_CLOSE IS NOT NULL;

    RETURN ''SmartFinance analytics tables refreshed successfully'';

END;
';

-- Existing scheduled daily refresh task.
CREATE OR REPLACE TASK SMARTFINANCE_DAILY_REFRESH
WAREHOUSE = SMARTFINANCE_WH
SCHEDULE = 'USING CRON 0 6 * * * Europe/Berlin'
AS
CALL REFRESH_SMARTFINANCE_ANALYTICS();

-- Resume the task after creation.
ALTER TASK SMARTFINANCE_DAILY_REFRESH RESUME;

-- Verify task configuration.
SHOW TASKS LIKE 'SMARTFINANCE_DAILY_REFRESH'
IN SCHEMA SMARTFINANCE_DB.FINANCE_SCHEMA;
