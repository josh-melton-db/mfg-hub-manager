import os
from databricks import sql
import pandas as pd
from databricks.sdk.core import Config


def sqlQuery(query: str) -> pd.DataFrame:
    """Executes a SQL query against the Databricks SQL endpoint and returns a DataFrame."""
    print("Attempting to connect to Databricks...")
    cfg = Config()  # Pull environment variables for auth
    print("Config initialized:", cfg.host)  # Print the host to verify configuration
    with sql.connect(
        server_hostname=cfg.host,
        http_path=f"/sql/1.0/warehouses/{os.getenv('DATABRICKS_WAREHOUSE_ID')}",
        credentials_provider=lambda: cfg.authenticate,
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute(query)  # Execute the SQL query
            return cursor.fetchall_arrow().to_pandas()
