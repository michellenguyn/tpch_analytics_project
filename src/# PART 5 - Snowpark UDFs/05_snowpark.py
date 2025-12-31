from snowflake.snowpark import Session
from snowflake.snowpark.functions import col, max as max_, sum as sum_, count, avg, datediff, current_date, date_trunc
from snowflake.snowpark.types import IntegerType, FloatType, StringType, BooleanType
import os
import matplotlib.pyplot as plt
from dotenv import load_dotenv

load_dotenv()

def create_session():
  connection_parameters = {
    "account": os.getenv("SNOWFLAKE_ACCOUNT"),
    "user": os.getenv("SNOWFLAKE_USER"),
    "password": os.getenv("SNOWFLAKE_PASSWORD"),
    "warehouse": os.getenv("SNOWFLAKE_WAREHOUSE", "COMPUTE_WH"),
    "database": os.getenv("SNOWFLAKE_DATABASE", "TPCH_ANALYTICS_DB"),
    "schema": os.getenv("SNOWFLAKE_SCHEMA", "UDFS")
  }

  session = Session.builder.configs(connection_parameters).create()
  print("Connected to Snowflake")
  return session

def customer_rfm_segmentation(session):
  # Calculate RFM metrics
  
  customers = session.table("CUSTOMER_SILVER")
  orders = session.table("ORDERS_SILVER")

  rfm_df = (customers
    .join(orders, customers["C_CUSTKEY"] == orders["O_CUSTKEY"], "left")
    .group_by("C_CUSTKEY", "C_NAME")
    .agg([
      max_("O_ORDERDATE").alias("LAST_ORDER_DATE"),
      count("O_ORDERKEY").alias("FREQUENCY"),
      sum_("O_TOTALPRICE").alias("MONETARY")
    ])
    .with_column("RECENCY_DAYS", 
      datediff("day", col("LAST_ORDER_DATE"), current_date()))
  )
  
  rfm_df.write.mode("overwrite").save_as_table("CUSTOMER_RFM_SCORES")
  
  print(f"RFM Segmentation completed!")
  print(f"Total customers processed: {rfm_df.count()}")
  
  rfm_df.show(10)

def analyze_sales_trend(session):
  """Analyze monthly sales trends"""
    
  orders = session.table("ORDERS_SILVER")

  # Monthly aggregation
  monthly_sales = (orders
    .with_column("MONTH", date_trunc("month", col("O_ORDERDATE")))
    .group_by("MONTH")
    .agg([
      count("O_ORDERKEY").alias("ORDER_COUNT"),
      sum_("O_TOTALPRICE").alias("TOTAL_REVENUE"),
      avg("O_TOTALPRICE").alias("AVG_ORDER_VALUE")
    ])
    .sort("MONTH")
    )
  print(f"Monthly aggregation completed!")
  monthly_sales.show(10)
  
  # Convert to pandas for visualization
  df_pandas = monthly_sales.to_pandas()

  fig, axes = plt.subplots(nrows=3, ncols=1, figsize=(10, 12), sharex=True)

  axes[0].plot(df_pandas["MONTH"], df_pandas["TOTAL_REVENUE"])
  axes[0].set_ylabel("Total Revenue")

  axes[1].plot(df_pandas["MONTH"], df_pandas["ORDER_COUNT"])
  axes[1].set_ylabel("Order Count")

  axes[2].plot(df_pandas["MONTH"], df_pandas["AVG_ORDER_VALUE"])
  axes[2].set_ylabel("Average Order Value")
  axes[2].set_xlabel("Month")

  fig.suptitle(
    "Total Revenue, Order Count and Average Order Value by Month",
    fontsize=14
  )
  plt.xticks(rotation=45)
  plt.tight_layout()
  fig.savefig(
    "monthly_sales_analysis.png",
    dpi=300,
    bbox_inches="tight"
  )
  plt.show()

def main():
    session = None
    try:
        print("\n=== CREATE SESSION ===")
        session = create_session()

        print("\n=== Running Customer RFM Segmentation ===")
        customer_rfm_segmentation(session)

        print("\n=== Analyzing Monthly Sales Trend ===")
        analyze_sales_trend(session)

    except Exception as e:
        print("Error while running Snowpark job:")
        raise e

    finally:
        if session:
            session.close()
            print("\nSnowflake session closed")

if __name__ == "__main__":
    main()