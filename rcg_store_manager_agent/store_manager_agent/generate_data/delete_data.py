# Databricks notebook source
# Create widgets for catalog, bronze schema, and silver schema
dbutils.widgets.text("catalog_name", "rcg_employee_assistant", "Catalog Name")
dbutils.widgets.text("bronze_schema", "bronze", "Bronze Schema Name")
dbutils.widgets.text("silver_schema", "silver", "Silver Schema Name")
dbutils.widgets.text("gold_schema", "gold", "Gold Schema Name")


# Retrieve the widget values
catalog_name = dbutils.widgets.get("catalog_name")
bronze_schema = dbutils.widgets.get("bronze_schema")
silver_schema = dbutils.widgets.get("silver_schema")
gold_schema = dbutils.widgets.get("gold_schema")


# COMMAND ----------

import os
import shutil


def delete_all_files_in_folder(path):
    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)
        try:
            if os.path.isfile(file_path) or os.path.islink(file_path):
                os.unlink(file_path)
            elif os.path.isdir(file_path):
                shutil.rmtree(file_path)
        except Exception as e:
            print(f'Failed to delete {file_path}. Reason: {e}')

def delete_streaming_table_and_checkpoints(catalog_name, schema_name, table_name, checkpoint_path, schema_path=None):
    """
    Deletes a streaming table and its associated checkpoint and schema locations.

    :param catalog_name: The catalog name.
    :param schema_name: The schema name.
    :param table_name: The table name to be deleted.
    :param checkpoint_path: The path to the checkpoint location.
    :param schema_path: The path to the schema location, if applicable.
    """
    # Drop the table
    spark.sql(f"DROP TABLE IF EXISTS {catalog_name}.{schema_name}.{table_name}")

    # Remove the checkpoint location
    dbutils.fs.rm(checkpoint_path, recurse=True)

    # Remove the schema location if provided
    if schema_path:
        dbutils.fs.rm(schema_path, recurse=True)


# COMMAND ----------

# Define the path where the JSON files will be written (Databricks DBFS path)
output_path = "/Volumes/rcg_employee_assistant/bronze/store_transactions_raw"

delete_all_files_in_folder(output_path)

# COMMAND ----------

# Example usage for bronze_store_transactions
delete_streaming_table_and_checkpoints(
    catalog_name=catalog_name,
    schema_name=bronze_schema,
    table_name="store_transactions",
    checkpoint_path="/tmp/checkpoints/bronze_store_transactions",
    schema_path="/tmp/schema/bronze_store_transactions"
)

# COMMAND ----------

# Example usage for silver schema tables
delete_streaming_table_and_checkpoints(
    catalog_name=catalog_name,
    schema_name=silver_schema,
    table_name="fct_transactions",
    checkpoint_path="/tmp/checkpoints/fct_transactions"
)

# COMMAND ----------

delete_streaming_table_and_checkpoints(
    catalog_name=catalog_name,
    schema_name=silver_schema,
    table_name="fct_transactions_line_items",
    checkpoint_path="/tmp/checkpoints/fct_transactions_line_items"
)

# COMMAND ----------

# Example usage for hourly_sales
delete_streaming_table_and_checkpoints(
    catalog_name=catalog_name,
    schema_name=bronze_schema,
    table_name="hourly_sales_stream",
    checkpoint_path="/tmp/checkpoints/hourly_sales_stream"
)

# COMMAND ----------

# Example usage for hourly_sales
delete_streaming_table_and_checkpoints(
    catalog_name=catalog_name,
    schema_name=gold_schema,
    table_name="hourly_sales_latest",
    checkpoint_path="/tmp/checkpoints/hourly_sales_latest"
)



# COMMAND ----------

# Example usage for hourly_sales
delete_streaming_table_and_checkpoints(
    catalog_name=catalog_name,
    schema_name=silver_schema,
    table_name="forecasted_demand",
    checkpoint_path="/tmp/checkpoints/forecasted_demand"
)





# COMMAND ----------

