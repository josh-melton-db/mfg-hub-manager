# Databricks notebook source
# Define the catalog and schema
catalog = "asong_dev"
schema = "store_operations_demo"

# Create table statements with parameterized catalog and schema
create_daily_otd_table = f"""
CREATE TABLE IF NOT EXISTS {catalog}.{schema}.daily_otd (
    date DATE,
    total_otd INT,
    transaction_count INT,
    compared_to_previous DECIMAL(5,2),  -- percentage
    PRIMARY KEY (date)
);
"""

create_product_otd_table = f"""
CREATE TABLE IF NOT EXISTS {catalog}.{schema}.product_otd (
    product_id VARCHAR(50),
    product_name VARCHAR(100),
    units_delivered INT,
    otd_count INT,
    date DATE,
    PRIMARY KEY (product_id, date)
);
"""

create_inventory_table = f"""
CREATE TABLE IF NOT EXISTS {catalog}.{schema}.inventory (
    product_id VARCHAR(50),
    product_name VARCHAR(100),
    current_stock INT,
    minimum_stock INT,
    reorder_point INT,
    category VARCHAR(50),
    last_updated TIMESTAMP,
    PRIMARY KEY (product_id)
);
"""

create_stock_alerts_table = f"""
CREATE TABLE IF NOT EXISTS {catalog}.{schema}.stock_alerts (
    alert_id BIGINT GENERATED ALWAYS AS IDENTITY,
    product_id VARCHAR(50),
    alert_level STRING,  -- Use STRING instead of ENUM
    created_at TIMESTAMP,
    PRIMARY KEY (alert_id)
);
"""

create_employee_schedule_table = f"""
CREATE TABLE IF NOT EXISTS {catalog}.{schema}.employee_schedule (
    schedule_id BIGINT GENERATED ALWAYS AS IDENTITY,
    employee_id VARCHAR(50),
    employee_name VARCHAR(100),
    shift_start TIMESTAMP,  -- Use TIMESTAMP instead of DATETIME
    shift_end TIMESTAMP,    -- Use TIMESTAMP instead of DATETIME
    status STRING,  -- Use STRING instead of ENUM
    PRIMARY KEY (schedule_id)
);
"""

create_employee_performance_table = f"""
CREATE TABLE IF NOT EXISTS {catalog}.{schema}.employee_performance (
    employee_id VARCHAR(50),
    date DATE,
    performance_score DECIMAL(3,1),  -- 0-10 scale
    otd_total INT,
    customers_served INT,
    PRIMARY KEY (employee_id, date)
);
"""

# Function to execute SQL statements using Spark
def execute_sql(statement):
    try:
        spark.sql(statement)
        print(f"Successfully executed SQL: {statement}")
    except Exception as e:
        print(f"Error executing SQL: {statement}\n{e}")


# Execute the create table statements
execute_sql(create_daily_otd_table)
execute_sql(create_product_otd_table)
execute_sql(create_inventory_table)
execute_sql(create_stock_alerts_table)
execute_sql(create_employee_schedule_table)
execute_sql(create_employee_performance_table)


# COMMAND ----------

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, window, sum as _sum, expr, current_timestamp, hour, minute

# Initialize Spark session
spark = SparkSession.builder \
    .appName("OTDMetrics") \
    .getOrCreate()

# Read the transactions table as a streaming DataFrame
transactions_df = spark.readStream.format("delta").table("transactions")

# Read the forecasted on-time delivery table as a static DataFrame
forecast_df = spark.read.format("delta").table("hourly_forecast")

# Calculate Hourly On-Time Deliveries
hourly_otd_df = transactions_df \
    .withWatermark("timestamp", "1 hour") \
    .groupBy(window(col("timestamp"), "1 hour", "5 minutes")) \
    .agg(_sum("amount").alias("hourly_otd"))

# Get current time for prorating
current_time = current_timestamp()
current_hour = hour(current_time)
current_minute = minute(current_time)

# Prorate forecast based on the current 1-hour window
prorated_forecast_df = forecast_df \
    .withColumn("prorated_forecast", 
                expr(f"CASE WHEN hour = {current_hour} THEN forecast_amount * (1 - {current_minute}/60.0) " +
                     f"WHEN hour = {current_hour + 1} THEN forecast_amount * ({current_minute}/60.0) " +
                     "ELSE 0 END"))

# Join with hourly on-time deliveries to get the target
hourly_metrics_df = hourly_otd_df \
    .join(prorated_forecast_df, expr("hour(window.start) = hour"), "left") \
    .withColumn("hourly_target", col("prorated_forecast")) \
    .withColumn("hourly_otd_percentage", (col("hourly_otd") / col("hourly_target")) * 100)

# Calculate Daily On-Time Deliveries
daily_otd_df = transactions_df \
    .withColumn("date", col("timestamp").cast("date")) \
    .groupBy("date") \
    .agg(_sum("amount").alias("daily_otd"))

# Calculate pro-rated daily target
daily_forecast_df = forecast_df \
    .filter(hour(col("hour")) <= current_hour) \
    .groupBy() \
    .agg(_sum("forecast_amount").alias("pro_rated_target"))

# Join daily on-time deliveries with pro-rated target
daily_metrics_df = daily_otd_df \
    .join(daily_forecast_df) \
    .withColumn("daily_otd_percentage", (col("daily_otd") / col("pro_rated_target")) * 100)

# Write the results to a Delta table
query = hourly_metrics_df \
    .union(daily_metrics_df) \
    .writeStream \
    .format("delta") \
    .outputMode("complete") \
    .option("checkpointLocation", "/path/to/checkpoint") \
    .table("streaming_metrics")

query.awaitTermination()