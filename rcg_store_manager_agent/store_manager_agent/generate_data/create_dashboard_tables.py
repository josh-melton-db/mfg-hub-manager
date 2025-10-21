# Databricks notebook source
from pyspark.sql import functions as F
from .simulate_data_stream import REGIONS


# Create widgets for catalog and schema
dbutils.widgets.text("catalog_name", "rcg_employee_assistant", "Catalog Name")
dbutils.widgets.text("silver_schema", "silver", "Silver Schema Name")
dbutils.widgets.text("gold_schema", "gold", "Gold Schema Name")

# Retrieve the widget values
catalog_name = dbutils.widgets.get("catalog_name")
silver_schema = dbutils.widgets.get("silver_schema")
gold_schema = dbutils.widgets.get("gold_schema")


# COMMAND ----------

# MAGIC %sql
# MAGIC select distinct date_trunc('day', transaction_time) as transaction_date from rcg_employee_assistant.silver.fct_transactions

# COMMAND ----------

# Read the transactions table as a streaming DataFrame
transactions_df = spark.readStream.format("delta").option("withEventTimeOrder", "true").table(f"{catalog_name}.{silver_schema}.fct_transactions")

# Calculate Hourly Sales by Store ID
hourly_sales_df = transactions_df \
    .withWatermark("transaction_time", "1 minute") \
    .groupBy(
        F.window(F.col("transaction_time"), "1 hour", "1 minute").alias("window"),
        "store_id"
    ) \
    .agg(
        F.sum("total_amount").alias("hourly_sales"),
        F.count('*').alias("hourly_transactions")
    ) \
    .select(
        F.col("store_id"),
        F.current_timestamp().alias("as_of_timestamp"),
        F.col("window.start").alias("window_start"),
        F.col("window.end").alias("window_end"),
        F.col("hourly_sales"),
        F.col("hourly_transactions")
    )


# Write the results to a Delta table using merge for upserts
query = hourly_sales_df.writeStream \
    .format("delta") \
    .outputMode("append") \
    .option("checkpointLocation", "/tmp/checkpoints/hourly_sales_stream_2") \
    .trigger(processingTime='1 minute') \
    .toTable(f"{catalog_name}.{gold_schema}.hourly_sales_stream_2")

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from ${catalog_name}.${gold_schema}.hourly_sales_stream_2 where store_id=9
# MAGIC     ORDER BY as_of_timestamp DESC 
# MAGIC     

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from ${catalog_name}.${silver_schema}.fct_transactions where store_id=9 order by transaction_time desc limit 5

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from ${catalog_name}.${gold_schema}.hourly_sales_stream where store_id=1 order by as_of_timestamp desc

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from ${catalog_name}.${gold_schema}.hourly_sales_stream where store_id=9 order by as_of_timestamp desc, window_start desc

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE ${catalog_name}.${gold_schema}.hourly_sales_stream_copy
# MAGIC AS
# MAGIC SELECT *
# MAGIC FROM ${catalog_name}.${gold_schema}.hourly_sales_stream
# MAGIC WHERE 1=0

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from ${catalog_name}.${gold_schema}.hourly_sales_stream_copy where store_id=9 

# COMMAND ----------

# Define the Delta table path or name
delta_table_path = f"{catalog_name}.{gold_schema}.hourly_sales_latest"




# # Write the results to a Delta table, overwriting with each batch
# query = hourly_sales_df.writeStream \
#     .format("delta") \
#     .outputMode("complete") \
#     .option("checkpointLocation", "/tmp/checkpoints/hourly_sales_latest") \
#     .trigger(processingTime='1 minute') \
#     .toTable(f"{catalog_name}.{gold_schema}.hourly_sales_latest")


# Function to perform the merge
def upsert_to_delta(batch_df, batch_id):
    if batch_df.isEmpty():
        print(f"Batch {batch_id} is empty. Skipping upsert.")
        return
    
    batch_df.createOrReplaceTempView("updates")
    print(f"Batch {batch_id}: Temporary view 'updates' created.")
    
    spark.sql(f"""
        MERGE INTO {delta_table_path} AS target
        USING updates
        ON target.store_id = updates.store_id AND target.window_start = updates.window_start AND update.as_of_timestamp >= updates.as_of_timestamp
        WHEN MATCHED THEN
          UPDATE SET *
        WHEN NOT MATCHED THEN
          INSERT *
    """)
    print(f"Batch {batch_id}: Merge completed.")

# Write the results to a Delta table using merge for upserts
query = hourly_sales_df.writeStream \
    .format("delta") \
    .option("checkpointLocation", "/tmp/checkpoints/hourly_sales_latest") \
    .foreachBatch(upsert_to_delta) \
    .trigger(processingTime='1 minute') \
    .start()

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from ${catalog_name}.${gold_schema}.hourly_sales_latest where store_id=9 

# COMMAND ----------

