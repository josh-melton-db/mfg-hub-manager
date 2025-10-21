# Databricks notebook source
from pyspark.sql.functions import col, avg, window, concat, lit, md5
from pyspark.sql import functions as F
from pyspark.sql.types import StructType, StructField, StringType, TimestampType, DoubleType
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, ArrayType, DoubleType, TimestampType

# COMMAND ----------

# Create widgets for catalog, bronze schema, and silver schema
dbutils.widgets.text("catalog_name", "rcg_employee_assistant", "Catalog Name")
dbutils.widgets.text("bronze_schema", "bronze", "Bronze Schema Name")
dbutils.widgets.text("silver_schema", "silver", "Silver Schema Name")

# Retrieve the widget values
catalog_name = dbutils.widgets.get("catalog_name")
bronze_schema = dbutils.widgets.get("bronze_schema")
silver_schema = dbutils.widgets.get("silver_schema")

# COMMAND ----------

# Define the schema for the JSON files
schema = StructType([
    StructField("transaction_id", StringType(), True),
    StructField("store_id", StringType(), True),
    StructField("customer_id", StringType(), True),
    StructField("employee_id", StringType(), True),
    StructField("transaction_time", TimestampType(), True),
    StructField("total_amount", DoubleType(), True),
    StructField("transaction_status", StringType(), True),
    StructField("line_items", ArrayType(StructType([
        StructField("product_id", StringType(), True),
        StructField("quantity_sold", IntegerType(), True),
        StructField("unit_price", DoubleType(), True),
        StructField("total_price", DoubleType(), True)
    ])), True)
])

# Define the source path
source_path = f"/Volumes/{catalog_name}/{bronze_schema}/store_transactions_raw"

# Read the JSON files into a streaming DataFrame using Auto Loader with the defined schema
df = (spark.readStream
      .format("cloudFiles")
      .option("cloudFiles.format", "json")
      .option("cloudFiles.schemaLocation", "/tmp/schema/bronze_store_transactions")
      .schema(schema)
      .option("trigger.type", "availableNow")
      .load(source_path))

# Write the streaming DataFrame to a bronze table
(df.writeStream
   .format("delta")
   .option("checkpointLocation", "/tmp/checkpoints/bronze_store_transactions")
   .toTable(f"{catalog_name}.{bronze_schema}.store_transactions"))

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from ${catalog_name}.${bronze_schema}.store_transactions

# COMMAND ----------

# Read from the bronze_store_transactions streaming table
bronze_df = spark.readStream.table(f"{catalog_name}.{bronze_schema}.store_transactions")

# Extract transactions data
transactions_df = bronze_df.select(
    "transaction_id",
    "store_id",
    "customer_id",
    "employee_id",
    "transaction_time",
    "total_amount",
    "transaction_status"
).distinct()

# Write transactions data to fct_transactions table
(transactions_df.writeStream
    .format("delta")
    .option("checkpointLocation", "/tmp/checkpoints/fct_transactions")
    .table(f"{catalog_name}.{silver_schema}.fct_transactions"))

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from ${catalog_name}.${silver_schema}.fct_transactions

# COMMAND ----------

# Transforming into Transaction Line Items Table (Fact Table)
line_items_df = bronze_df.selectExpr(
   "transaction_id", 
   "explode(line_items) as line_item"
).select(
   "transaction_id",
   "line_item.product_id",
   "line_item.quantity_sold",
   "line_item.unit_price",
   "line_item.total_price"
)

# Write transaction line items data to fct_transactions_line_items table
(line_items_df.writeStream
    .format("delta")
    .option("checkpointLocation", "/tmp/checkpoints/fct_transactions_line_items")
    .toTable(f"{catalog_name}.{silver_schema}.fct_transactions_line_items"))

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from ${catalog_name}.${silver_schema}.fct_transactions_line_items

# COMMAND ----------

# Read from the fct_transactions_line_items table
line_items_df = spark.readStream.table(f"{catalog_name}.{silver_schema}.fct_transactions_line_items")
# Define the schema for the forecast fact table
forecast_schema = StructType([
    StructField("forecast_id", StringType(), True),
    StructField("store_id", StringType(), True),
    StructField("product_id", StringType(), True),
    StructField("forecast_time", TimestampType(), True),
    StructField("forecasted_quantity", DoubleType(), True)
])

# Generate forecasted demand using a simple moving average
forecast_df = line_items_df.join(
    spark.readStream.table(f"{catalog_name}.{silver_schema}.fct_transactions"),
    "transaction_id"
).withWatermark("transaction_time", "1 hour").groupBy(
    window(col("transaction_time"), "1 hour").alias("hour"),
    col("store_id"),
    col("product_id")
).agg(
    avg("quantity_sold").alias("forecasted_quantity")
).select(
    md5(concat(col("store_id"), col("product_id"), col("hour").cast("string"))).alias("forecast_id"),
    col("store_id"),
    col("product_id"),
    col("hour").alias("forecast_time"),
    col("forecasted_quantity")
)

# Write the forecasted demand to a forecast fact table
(forecast_df.writeStream
    .format("delta")
    .outputMode("append")
    .option("checkpointLocation", "/tmp/checkpoints/forecasted_demand")
    .trigger(processingTime="1 minute")
    .toTable(f"{catalog_name}.{silver_schema}.forecasted_demand"))

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from ${catalog_name}.${silver_schema}.forecasted_demand

# COMMAND ----------

