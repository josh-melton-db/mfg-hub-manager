from dash import html, Input, Output, State
from utils.databricks import sqlQuery
import pandas as pd
import dash_leaflet as dl

# Sample data for store locations
def fetch_store_data():
    # Replace this with your actual data fetching logic
    return pd.DataFrame(
        {
            "store_id": [1, 2, 3],
            "latitude": [40.7128, 34.0522, 41.8781],
            "longitude": [-74.0060, -118.2437, -87.6298],
            "sales": [1000, 1500, 1200],
        }
    )


def fetch_latest_hourly_sales_and_transactions(store_id, catalog_name, gold_schema):
    query = f"""
    SELECT * 
    FROM {catalog_name}.{gold_schema}.hourly_sales_stream
    WHERE store_id = {store_id}
    ORDER BY as_of_timestamp DESC 
    LIMIT 1
    """
    data = sqlQuery(query)
    if not data.empty:
        return data.iloc[0]["hourly_sales"], data.iloc[0]["hourly_transactions"]
    else:
        return None, None


def fetch_daily_sales(store_id, catalog_name, gold_schema):
    query = f"""
    SELECT total_sales
    FROM {catalog_name}.{gold_schema}.daily_sales_mv
    WHERE store_id = {store_id}
    """
    data = sqlQuery(query)
    return data.iloc[0]["total_sales"] if not data.empty else None


def register_callbacks(app):
    # Callback to update hourly sales and transactions
    @app.callback(
        [
            Output("hourly-sales-value", "children"),
            Output("hourly-transactions-value", "children"),
        ],
        Input("interval-component", "n_intervals"),
    )
    def update_hourly_metrics(n):
        # Define the parameters for the query
        store_id = 9  # Example store_id, replace with actual value
        catalog_name = "rcg_employee_assistant"  # Replace with your actual catalog name
        gold_schema = "gold"  # Replace with your actual gold schema

        # Fetch the latest hourly sales and transactions data
        (
            latest_hourly_sales,
            latest_hourly_transactions,
        ) = fetch_latest_hourly_sales_and_transactions(
            store_id, catalog_name, gold_schema
        )

        # Return the updated values
        sales_text = (
            f"${latest_hourly_sales}"
            if latest_hourly_sales is not None
            else "No data available"
        )
        transactions_text = (
            f"{latest_hourly_transactions} transactions"
            if latest_hourly_transactions is not None
            else "No data available"
        )

        return sales_text, transactions_text

        # Callback to update the map with real-time sales data

    @app.callback(
        Output("daily-sales-value", "children"),
        [Input("sales-interval-component", "n_intervals")],
    )
    def update_daily_sales(n):
        catalog_name = "rcg_employee_assistant"
        gold_schema = "gold"
        store_id = 9  # Example store_id, replace with actual value
        daily_sales = fetch_daily_sales(store_id, catalog_name, gold_schema)
        return f"${daily_sales}" if daily_sales is not None else "No data available"


    @app.callback(
        Output("layer", "children"), [Input("map-interval-component", "n_intervals")]
    )
    def update_map(n):
        # Fetch the latest store data
        df = fetch_store_data()

        # Create markers for each store
        markers = [
            dl.Marker(
                position=(row["latitude"], row["longitude"]),
                children=[
                    dl.Tooltip(f"Store ID: {row['store_id']}"),
                    dl.Popup(
                        [
                            html.H4(f"Store ID: {row['store_id']}"),
                            html.P(f"Sales: ${row['sales']}"),
                        ]
                    ),
                ],
            )
            for index, row in df.iterrows()
        ]

        return markers
