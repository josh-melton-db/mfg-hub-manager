"""Database utilities for the Streamlit Store App."""

import os
import random
from datetime import datetime, timedelta

import pandas as pd
import streamlit as st
from databricks import sql
from databricks.sdk.core import Config

# Global constants
STORES_TABLE = "retail_consumer_goods.store_ops.dim_stores"


def get_connection():
    """Get a connection to Databricks SQL warehouse."""
    cfg = Config()
    return sql.connect(
        server_hostname=cfg.host,
        http_path=f"/sql/1.0/warehouses/{os.getenv('DATABRICKS_WAREHOUSE_ID')}",
        credentials_provider=lambda: cfg.authenticate,
    )


@st.cache_data(ttl=300)  # Cache for 5 minutes
def get_stores_from_databricks() -> pd.DataFrame:
    """Get stores from the actual Databricks dim_stores table."""
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                query_sql = f"""
                SELECT 
                    store_id,
                    store_name,
                    store_address,
                    store_city,
                    store_state,
                    store_zipcode,
                    store_country,
                    store_phone,
                    store_email,
                    store_area_sqft,
                    is_open_24_hours,
                    latitude,
                    longitude,
                    region_id
                FROM {STORES_TABLE}
                WHERE store_country = 'USA'
                ORDER BY store_name
                """
                cursor.execute(query_sql)

                # Fetch results and convert to DataFrame
                columns = [desc[0] for desc in cursor.description]
                rows = cursor.fetchall()

                if not rows:
                    st.warning("No stores found in the database. Using fallback data.")
                    return get_stores_fallback()

                df = pd.DataFrame(rows, columns=columns)

                # Convert to the format expected by the app
                stores_data = []
                for _, row in df.iterrows():
                    store_data = {
                        "id": row["store_id"],
                        "name": row["store_name"],
                        "address": row["store_address"],
                        "city": row["store_city"],
                        "state": row["store_state"],
                        "zip_code": row["store_zipcode"],
                        "phone": row["store_phone"],
                        "email": row["store_email"],
                        "size_sqft": int(row["store_area_sqft"])
                        if row["store_area_sqft"]
                        else 3000,
                        "rating": 4.5,  # Default rating since not in dim_stores
                        "type": "flagship"
                        if row["store_area_sqft"] and row["store_area_sqft"] > 3500
                        else "express",
                        "is_24_hours": row["is_open_24_hours"],
                        "latitude": row["latitude"],
                        "longitude": row["longitude"],
                        "region_id": row["region_id"],
                        # Default hours - could be enhanced with actual hours data
                        "hours": {
                            "monday": {"open": "08:00", "close": "22:00"},
                            "tuesday": {"open": "08:00", "close": "22:00"},
                            "wednesday": {"open": "08:00", "close": "22:00"},
                            "thursday": {"open": "08:00", "close": "22:00"},
                            "friday": {"open": "08:00", "close": "23:00"},
                            "saturday": {"open": "09:00", "close": "23:00"},
                            "sunday": {"open": "09:00", "close": "21:00"},
                        }
                        if not row["is_open_24_hours"]
                        else {
                            "monday": {"open": "24/7", "close": "24/7"},
                            "tuesday": {"open": "24/7", "close": "24/7"},
                            "wednesday": {"open": "24/7", "close": "24/7"},
                            "thursday": {"open": "24/7", "close": "24/7"},
                            "friday": {"open": "24/7", "close": "24/7"},
                            "saturday": {"open": "24/7", "close": "24/7"},
                            "sunday": {"open": "24/7", "close": "24/7"},
                        },
                    }
                    stores_data.append(store_data)

                return pd.DataFrame(stores_data)

    except Exception as e:
        st.error(f"Error connecting to Databricks: {str(e)}")
        st.info("Using fallback store data.")
        return get_stores_fallback()


@st.cache_data(ttl=3600)  # Cache for 1 hour since fallback data doesn't change
def get_stores_fallback() -> pd.DataFrame:
    """Fallback hub data when database is not available."""
    return pd.DataFrame(
        [
            {
                "id": "HUB001",
                "name": "Memphis Distribution Center",
                "address": "2800 Airways Blvd",
                "city": "Memphis",
                "state": "TN",
                "zip_code": "38114",
                "phone": "(901) 555-2000",
                "email": "memphis.ops@logistics.com",
                "size_sqft": 850000,
                "rating": 4.5,
                "type": "mega_hub",
                "is_24_hours": True,
                "latitude": 35.0447,
                "longitude": -89.9773,
                "region_id": "3",
                "daily_capacity": 125000,
                "hub_type": "Sortation + Distribution",
                "hours": {
                    "monday": {"open": "24/7", "close": "24/7"},
                    "tuesday": {"open": "24/7", "close": "24/7"},
                    "wednesday": {"open": "24/7", "close": "24/7"},
                    "thursday": {"open": "24/7", "close": "24/7"},
                    "friday": {"open": "24/7", "close": "24/7"},
                    "saturday": {"open": "24/7", "close": "24/7"},
                    "sunday": {"open": "24/7", "close": "24/7"},
                },
            },
            {
                "id": "HUB002",
                "name": "Chicago North Hub",
                "address": "5500 Industrial Pkwy",
                "city": "Chicago",
                "state": "IL",
                "zip_code": "60634",
                "phone": "(312) 555-3000",
                "email": "chicago.ops@logistics.com",
                "size_sqft": 620000,
                "rating": 4.3,
                "type": "regional_hub",
                "is_24_hours": True,
                "latitude": 41.9486,
                "longitude": -87.8120,
                "region_id": "3",
                "daily_capacity": 85000,
                "hub_type": "Distribution",
                "hours": {
                    "monday": {"open": "24/7", "close": "24/7"},
                    "tuesday": {"open": "24/7", "close": "24/7"},
                    "wednesday": {"open": "24/7", "close": "24/7"},
                    "thursday": {"open": "24/7", "close": "24/7"},
                    "friday": {"open": "24/7", "close": "24/7"},
                    "saturday": {"open": "24/7", "close": "24/7"},
                    "sunday": {"open": "24/7", "close": "24/7"},
                },
            },
            {
                "id": "HUB003",
                "name": "Los Angeles West Hub",
                "address": "12800 Commerce Way",
                "city": "Los Angeles",
                "state": "CA",
                "zip_code": "90021",
                "phone": "(213) 555-4000",
                "email": "la.ops@logistics.com",
                "size_sqft": 580000,
                "rating": 4.1,
                "type": "regional_hub",
                "is_24_hours": False,
                "latitude": 34.0333,
                "longitude": -118.2250,
                "region_id": "5",
                "daily_capacity": 72000,
                "hub_type": "Distribution",
                "hours": {
                    "monday": {"open": "06:00", "close": "22:00"},
                    "tuesday": {"open": "06:00", "close": "22:00"},
                    "wednesday": {"open": "06:00", "close": "22:00"},
                    "thursday": {"open": "06:00", "close": "22:00"},
                    "friday": {"open": "06:00", "close": "23:00"},
                    "saturday": {"open": "07:00", "close": "23:00"},
                    "sunday": {"open": "07:00", "close": "21:00"},
                },
            },
        ]
    )


def get_stores():
    """Get list of available stores from Databricks or fallback data."""
    # Check if we should use mock data from config
    config = st.session_state.get("config", {})
    if config.get("database", {}).get("mock", True):
        return get_stores_fallback()
    else:
        return get_stores_from_databricks()


def query(sql: str) -> pd.DataFrame:
    """
    Mock database query function that returns sample data.
    In production, this would connect to a real database.

    Args:
        sql: SQL query string

    Returns:
        DataFrame containing query results
    """
    # Sample data for different query types
    if "FROM sales" in sql:
        return (
            pd.DataFrame(
                {
                    "amount": [random.uniform(100, 1000) for _ in range(10)],
                    "created_at": [
                        datetime.now() - timedelta(hours=i) for i in range(10)
                    ],
                }
            )
            .agg({"amount": "sum"})
            .iloc[0]
        )

    elif "FROM orders" in sql:
        if "COUNT" in sql:
            return random.randint(5, 15)
        else:
            return pd.DataFrame(
                {
                    "id": range(1, 11),
                    "customer_name": [f"Customer {i}" for i in range(1, 11)],
                    "status": random.choices(
                        ["pending", "processing", "completed"], k=10
                    ),
                    "amount": [random.uniform(50, 500) for _ in range(10)],
                    "created_at": [
                        datetime.now() - timedelta(hours=i) for i in range(10)
                    ],
                }
            )

    elif "FROM inventory" in sql:
        if "COUNT" in sql and "stock_level < reorder_point" in sql:
            return random.randint(3, 8)
        elif "COUNT" in sql and "stock_level = 0" in sql:
            return random.randint(1, 4)
        elif "SUM" in sql:
            return random.uniform(10000, 50000)
        else:
            return pd.DataFrame(
                {
                    "id": range(1, 11),
                    "name": [f"Product {i}" for i in range(1, 11)],
                    "category": random.choices(
                        ["Electronics", "Clothing", "Food", "Home"], k=10
                    ),
                    "stock_level": [random.randint(0, 100) for _ in range(10)],
                    "reorder_point": [20] * 10,
                    "unit_price": [random.uniform(10, 200) for _ in range(10)],
                }
            )

    elif "FROM staff" in sql:
        if "COUNT" in sql:
            if "active" in sql:
                return random.randint(8, 12)
            elif "on_leave" in sql:
                return random.randint(1, 3)
            elif "scheduled" in sql:
                return random.randint(4, 8)
        else:
            return pd.DataFrame(
                {
                    "id": range(1, 6),
                    "name": [f"Employee {i}" for i in range(1, 6)],
                    "role": random.choices(["Store Associate", "Manager"], k=5),
                    "start_time": [
                        "9:00 AM",
                        "10:00 AM",
                        "11:00 AM",
                        "2:00 PM",
                        "3:00 PM",
                    ],
                    "end_time": [
                        "5:00 PM",
                        "6:00 PM",
                        "7:00 PM",
                        "10:00 PM",
                        "11:00 PM",
                    ],
                }
            )

    elif "FROM alerts" in sql:
        alert_types = {
            "inventory": [
                "Low stock alert: 5 items below reorder point",
                "Out of stock: Product X needs immediate reorder",
            ],
            "order": [
                "High volume of pending orders",
                "Order #123 delayed in processing",
            ],
            "staff": [
                "Coverage needed for evening shift",
                "Staff meeting reminder: 3 PM today",
            ],
        }

        if "type = 'inventory'" in sql:
            messages = alert_types["inventory"]
        elif "type = 'order'" in sql:
            messages = alert_types["order"]
        elif "type = 'staff'" in sql:
            messages = alert_types["staff"]
        else:
            messages = sum(alert_types.values(), [])

        return pd.DataFrame(
            {
                "id": range(len(messages)),
                "type": ["warning"] * len(messages),
                "message": messages,
                "status": ["active"] * len(messages),
                "priority": ["high"] * len(messages),
            }
        )

    return pd.DataFrame()
