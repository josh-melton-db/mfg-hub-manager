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
            "otd": [1000, 1500, 1200],
        }
    )


def fetch_latest_hourly_otd_and_transactions(store_id, catalog_name, gold_schema):
    query = f"""
    SELECT * 
    FROM {catalog_name}.{gold_schema}.hourly_otd_stream
    WHERE store_id = {store_id}
    ORDER BY as_of_timestamp DESC 
    LIMIT 1
    """
    data = sqlQuery(query)
    if not data.empty:
        return data.iloc[0]["hourly_otd"], data.iloc[0]["hourly_transactions"]
    else:
        return None, None


def fetch_daily_otd(store_id, catalog_name, gold_schema):
    query = f"""
    SELECT total_otd
    FROM {catalog_name}.{gold_schema}.daily_otd_mv
    WHERE store_id = {store_id}
    """
    data = sqlQuery(query)
    return data.iloc[0]["total_otd"] if not data.empty else None


def register_callbacks(app):
    # Callback to update hourly on-time deliveries and transactions
    @app.callback(
        [
            Output("hourly-otd-value", "children"),
            Output("hourly-transactions-value", "children"),
        ],
        Input("interval-component", "n_intervals"),
    )
    def update_hourly_metrics(n):
        # Define the parameters for the query
        store_id = 9  # Example store_id, replace with actual value
        catalog_name = "rcg_employee_assistant"  # Replace with your actual catalog name
        gold_schema = "gold"  # Replace with your actual gold schema

        # Fetch the latest hourly on-time deliveries and transactions data
        (
            latest_hourly_otd,
            latest_hourly_transactions,
        ) = fetch_latest_hourly_otd_and_transactions(
            store_id, catalog_name, gold_schema
        )

        # Return the updated values
        otd_text = (
            f"{latest_hourly_otd}"
            if latest_hourly_otd is not None
            else "No data available"
        )
        transactions_text = (
            f"{latest_hourly_transactions} transactions"
            if latest_hourly_transactions is not None
            else "No data available"
        )

        return otd_text, transactions_text

        # Callback to update the map with real-time on-time delivery data

    @app.callback(
        Output("daily-otd-value", "children"),
        [Input("otd-interval-component", "n_intervals")],
    )
    def update_daily_otd(n):
        catalog_name = "rcg_employee_assistant"
        gold_schema = "gold"
        store_id = 9  # Example store_id, replace with actual value
        daily_otd = fetch_daily_otd(store_id, catalog_name, gold_schema)
        return f"{daily_otd}" if daily_otd is not None else "No data available"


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
                            html.P(f"On-Time Deliveries: {row['otd']}"),
                        ]
                    ),
                ],
            )
            for index, row in df.iterrows()
        ]

        return markers
