USE DATABASE TPCH_ANALYTICS_DB;
USE SCHEMA TPCH_ANALYTICS_DB.UDFS;

-- UDF 1: Phân loại khách hàng theo revenue
CREATE OR REPLACE FUNCTION CUST_CATEGORIZE(total_revenue NUMBER)
RETURNS STRING
LANGUAGE SQL
COMMENT = 'Categorize customer by total_revenue'
AS
$$
    CASE 
        WHEN total_revenue >= 500000 THEN 'VIP'
        WHEN total_revenue >= 200000 THEN 'GOLD'
        WHEN total_revenue >= 100000 THEN 'SILVER'
        WHEN total_revenue >= 50000 THEN 'BRONZE'
        ELSE 'STANDARD'
    END
$$;

SELECT 
    C_NAME,
    TOTAL_SPENT,
    CUST_CATEGORIZE(TOTAL_SPENT) AS RANK
FROM TPCH_ANALYTICS_DB.ANALYTICS.CUSTOMER_LTV;

-- UDF 2: Validate phone number
CREATE OR REPLACE FUNCTION VALIDATE_PHONE(phone STRING)
RETURNS BOOLEAN
LANGUAGE PYTHON
RUNTIME_VERSION = '3.10'
HANDLER = 'validate_phone'
COMMENT = 'Validate phone format XX-XXX-XXX-XXXX'
AS
$$
import re

def validate_phone(phone):
    """Validate phone format"""
    if phone is None:
        return False

    pattern = r'^[0-9]{2}-[0-9]{3}-[0-9]{3}-[0-9]{4}$'
    return bool(re.match(pattern, phone))
$$;

SELECT
    C_PHONE,
    VALIDATE_PHONE(C_PHONE) AS IS_PHONE
FROM TPCH_ANALYTICS_DB.ANALYTICS.CUSTOMER_SENSITIVE;

-- UDF 3: Validate email
CREATE OR REPLACE FUNCTION VALIDATE_EMAIL(email STRING)
RETURNS BOOLEAN
LANGUAGE PYTHON
RUNTIME_VERSION = '3.10'
HANDLER = 'validate_email'
COMMENT = 'Validate email format using regex'
AS
$$
import re

def validate_email(email):
    """Validate email format"""
    if email is None:
        return False

    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))
$$;

SELECT
    EMAIL,
    VALIDATE_EMAIL(EMAIL) AS IS_EMAIL
FROM TPCH_ANALYTICS_DB.ANALYTICS.CUSTOMER_SENSITIVE;