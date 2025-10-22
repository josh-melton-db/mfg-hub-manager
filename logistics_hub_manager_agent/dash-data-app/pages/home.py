import os
from databricks import sql
import pandas as pd
import plotly.graph_objects as go
import dash
from dash import dcc, html, Input, Output, State
import plotly.express as px
import dash_bootstrap_components as dbc
import dash_ag_grid as dag
from databricks.sdk.core import Config
import json
from utils.databricks import sqlQuery
import dash_leaflet as dl
import dash_leaflet.express as dlx

# Register this file as a page in Dash Pages
dash.register_page(
    __name__, path="/", name="Home", order=0  # This will make it appear first
)


# Sample data for today's on-time delivery and forecast
today_actual_otd = 3500  # Example actual on-time deliveries for today
today_forecasted_otd = 4000  # Example forecasted on-time deliveries for today

# Calculate the percentage of actual on-time delivery to forecasted
otd_percentage = (today_actual_otd / today_forecasted_otd) * 100


# Sample data for the new metrics
hourly_otd = 500  # Example hourly on-time deliveries
hourly_target = 600  # Example hourly target
daily_otd = 3500  # Example daily on-time deliveries
pro_rated_target = 4000  # Example pro-rated target
average_transaction_size = 50  # Example average transaction size
transaction_size_target = 55  # Example transaction size target
transactions_per_hour = 10  # Example transactions per hour


# Sample data for store locations
store_data = pd.DataFrame(
    {
        "store_id": [1, 2, 3],
        "latitude": [40.7128, 34.0522, 41.8781],
        "longitude": [-74.0060, -118.2437, -87.6298],
        "otd": [1000, 1500, 1200],
    }
)

# # Mapbox access token
# mapbox_access_token = os.environ.get("MAPBOX_ACCESS_TOKEN")
# px.set_mapbox_access_token(mapbox_access_token)

# # Create a map figure with a sleek Mapbox style
# map_fig = px.scatter_mapbox(
#     store_data,
#     lat="latitude",
#     lon="longitude",
#     hover_name="store_id",
#     hover_data=["otd"],
#     zoom=3,
#     height=500,
#     mapbox_style="mapbox://styles/mapbox/standard"
# )

# # Use a sleek Mapbox style
# map_fig.update_layout(
#     mapbox=dict(
#         accesstoken=mapbox_access_token,
#         style="streets"  # Change this to any other style you prefer
#     )
# )

# map_fig.update_layout(mapbox_style="streets")


# Define the app layout
layout = dbc.Container(
    dbc.Col(
        [
            dcc.Location(id="url"),
            # Add the map
            dbc.Row(
                [
                    dl.Map(
                        [dl.TileLayer(), dl.LayerGroup(id="layer")],
                        style={"width": "100%", "height": "500px"},
                        center=(39.8283, -98.5795),  # Center of the US
                        zoom=4,
                        id="map",
                    ),
                    # Interval component for real-time updates
                    dcc.Interval(
                        id="map-interval-component",
                        interval=60 * 1000,  # Update every minute
                        n_intervals=0,
                    ),
                ]
            ),
            # Header
            dbc.Row(
                [
                    dbc.Col(
                        html.H1(
                            "Store Operations Management Dashboard",
                            className="text-center mb-1",
                            style={"font-size": "1.5rem", "margin-top": "0.5rem"},
                        ),
                        width=12,
                    )
                ]
            ),
            # Main content row with three columns
            dbc.Row(
                [
                    # Column 1: On-Time Delivery Performance
                    dbc.Col(
                        [
                            html.Div(
                                [
                                    html.H3(
                                        "On-Time Delivery Performance",
                                        className="text-primary",
                                        style={"font-size": "1.2rem"},
                                    ),
                                    # Key Metrics Cards
                                    dbc.Row(
                                        [
                                            dbc.Col(
                                                dbc.Card(
                                                    [  # Add the Interval component here
                                                        dcc.Interval(
                                                            id="interval-component",
                                                            interval=60
                                                            * 1000,  # 1 minute in milliseconds
                                                            n_intervals=0,
                                                        ),
                                                        dbc.CardBody(
                                                            [
                                                                html.H5(
                                                                    "Hourly On-Time Deliveries",
                                                                    className="card-title",
                                                                    style={
                                                                        "font-size": "0.9rem",
                                                                        "font-weight": "bold",
                                                                    },
                                                                ),
                                                                html.H3(
                                                                    id="hourly-otd-value",
                                                                    children=f"{hourly_otd}",
                                                                    className="text-success"
                                                                    if hourly_otd
                                                                    >= hourly_target
                                                                    else "text-danger",
                                                                    style={
                                                                        "font-size": "1.2rem",
                                                                        "margin-bottom": "0.5rem",
                                                                    },
                                                                ),
                                                                html.P(
                                                                    f"Target: {hourly_target}",
                                                                    className="text-muted",
                                                                    style={
                                                                        "font-size": "0.8rem",
                                                                        "margin-bottom": "0.5rem",
                                                                    },
                                                                ),
                                                                html.P(
                                                                    "Below target. Review delivery processes.",
                                                                    className="text-danger"
                                                                    if hourly_otd
                                                                    < hourly_target
                                                                    else "text-success",
                                                                    style={
                                                                        "font-size": "0.8rem"
                                                                    },
                                                                ),
                                                            ]
                                                        ),
                                                    ],
                                                    className="mb-2",
                                                    style={
                                                        "height": "150px",
                                                        "border-radius": "10px",
                                                        "box-shadow": "0 4px 8px rgba(0, 0, 0, 0.1)",
                                                        "border": "none",
                                                    },
                                                ),
                                                width=6,
                                            ),
                                            dbc.Col(
                                                dbc.Card(
                                                    [dcc.Interval(
                                                            id="otd-interval-component",
                                                            interval=60 * 1000,  # 1 minute in milliseconds
                                                            n_intervals=0,
                                                        ),
                                                        dbc.CardBody(
                                                            [
                                                                html.H5(
                                                                    "Daily On-Time Deliveries",
                                                                    className="card-title",
                                                                    style={
                                                                        "font-size": "0.9rem",
                                                                        "font-weight": "bold",
                                                                    },
                                                                ),
                                                                html.H3(
                                                                    id="daily-otd-value",
                                                                    children=f"{daily_otd}",
                                                                    className="text-success"
                                                                    if daily_otd
                                                                    >= pro_rated_target
                                                                    else "text-danger",
                                                                    style={
                                                                        "font-size": "1.2rem",
                                                                        "margin-bottom": "0.5rem",
                                                                    },
                                                                ),
                                                                html.P(
                                                                    f"Pro-rated Target: {pro_rated_target}",
                                                                    className="text-muted",
                                                                    style={
                                                                        "font-size": "0.8rem",
                                                                        "margin-bottom": "0.5rem",
                                                                    },
                                                                ),
                                                                html.P(
                                                                    "On track to meet daily target."
                                                                    if daily_otd
                                                                    >= pro_rated_target
                                                                    else "Consider reviewing delivery processes.",
                                                                    className="text-success"
                                                                    if daily_otd
                                                                    >= pro_rated_target
                                                                    else "text-danger",
                                                                    style={
                                                                        "font-size": "0.8rem"
                                                                    },
                                                                ),
                                                            ]
                                                        )
                                                    ],
                                                    className="mb-2",
                                                    style={
                                                        "height": "150px",
                                                        "border-radius": "10px",
                                                        "box-shadow": "0 4px 8px rgba(0, 0, 0, 0.1)",
                                                        "border": "none",
                                                    },
                                                ),
                                                width=6,
                                            ),
                                            dbc.Col(
                                                dbc.Card(
                                                    [
                                                        dbc.CardBody(
                                                            [
                                                                html.H5(
                                                                    "Average Transaction Size",
                                                                    className="card-title",
                                                                    style={
                                                                        "font-size": "0.9rem",
                                                                        "font-weight": "bold",
                                                                    },
                                                                ),
                                                                html.H3(
                                                                    f"${average_transaction_size}",
                                                                    className="text-success"
                                                                    if average_transaction_size
                                                                    >= transaction_size_target
                                                                    else "text-danger",
                                                                    style={
                                                                        "font-size": "1.2rem",
                                                                        "margin-bottom": "0.5rem",
                                                                    },
                                                                ),
                                                                html.P(
                                                                    f"Target: ${transaction_size_target}",
                                                                    className="text-muted",
                                                                    style={
                                                                        "font-size": "0.8rem",
                                                                        "margin-bottom": "0.5rem",
                                                                    },
                                                                ),
                                                                html.P(
                                                                    "Encourage upselling to increase transaction size."
                                                                    if average_transaction_size
                                                                    < transaction_size_target
                                                                    else "Transaction size is healthy.",
                                                                    className="text-danger"
                                                                    if average_transaction_size
                                                                    < transaction_size_target
                                                                    else "text-success",
                                                                    style={
                                                                        "font-size": "0.8rem"
                                                                    },
                                                                ),
                                                            ]
                                                        )
                                                    ],
                                                    className="mb-2",
                                                    style={
                                                        "height": "150px",
                                                        "border-radius": "10px",
                                                        "box-shadow": "0 4px 8px rgba(0, 0, 0, 0.1)",
                                                        "border": "none",
                                                    },
                                                ),
                                                width=6,
                                            ),
                                            dbc.Col(
                                                dbc.Card(
                                                    [
                                                        dbc.CardBody(
                                                            [
                                                                html.H5(
                                                                    "Transactions Per Hour",
                                                                    className="card-title",
                                                                    style={
                                                                        "font-size": "0.9rem",
                                                                        "font-weight": "bold",
                                                                    },
                                                                ),
                                                                html.H3(
                                                                    id="hourly-transactions-value",
                                                                    children=f"{transactions_per_hour}",
                                                                    className="text-success",
                                                                    style={
                                                                        "font-size": "1.2rem",
                                                                        "margin-bottom": "0.5rem",
                                                                    },
                                                                ),
                                                                html.P(
                                                                    "Maintain current pace to meet targets.",
                                                                    className="text-success",
                                                                    style={
                                                                        "font-size": "0.8rem"
                                                                    },
                                                                ),
                                                            ]
                                                        )
                                                    ],
                                                    className="mb-2",
                                                    style={
                                                        "height": "150px",
                                                        "border-radius": "10px",
                                                        "box-shadow": "0 4px 8px rgba(0, 0, 0, 0.1)",
                                                        "border": "none",
                                                    },
                                                ),
                                                width=6,
                                            ),
                                        ]
                                    ),
                                    # On-Time Delivery Graph
                                    dcc.Graph(
                                        id="otd-trend",
                                        figure={
                                            "data": [
                                                {
                                                    "x": [1, 2, 3, 4],
                                                    "y": [4, 1, 2, 5],
                                                    "type": "line",
                                                    "name": "On-Time Deliveries",
                                                }
                                            ],
                                            "layout": {
                                                "title": "Daily On-Time Delivery Trend",
                                                "title_font_size": 12,
                                            },
                                        },
                                        style={"height": "200px"},
                                    ),
                                    # Top Products Table
                                    html.H5(
                                        "Top On-Time Delivery Products",
                                        className="mt-2",
                                        style={"font-size": "1rem"},
                                    ),
                                    dag.AgGrid(
                                        id="top-products-grid",
                                        columnDefs=[
                                            {
                                                "headerName": "Product",
                                                "field": "product",
                                            },
                                            {
                                                "headerName": "Units Sold",
                                                "field": "units",
                                            },
                                        ],
                                        rowData=[
                                            {"product": "Product A", "units": 150},
                                            {"product": "Product B", "units": 120},
                                        ],
                                        style={"height": "150px"},
                                    ),
                                ],
                                className="border p-2 rounded",
                            )
                        ],
                        width=4,
                    ),
                    # Column 2: Inventory Performance
                    dbc.Col(
                        [
                            html.Div(
                                [
                                    html.H3(
                                        "Inventory Management",
                                        className="text-primary",
                                        style={"font-size": "1.2rem"},
                                    ),
                                    # Key Metrics
                                    dbc.Row(
                                        [
                                            dbc.Col(
                                                dbc.Card(
                                                    [
                                                        dbc.CardBody(
                                                            [
                                                                html.H5(
                                                                    "Overall Item Availability",
                                                                    className="card-title",
                                                                    style={
                                                                        "font-size": "0.9rem"
                                                                    },
                                                                ),
                                                                html.H3(
                                                                    "98.1%",
                                                                    className="text-success",
                                                                    style={
                                                                        "font-size": "1.2rem"
                                                                    },
                                                                ),
                                                                html.P(
                                                                    "Target: 98.1%",
                                                                    className="text-muted",
                                                                    style={
                                                                        "font-size": "0.8rem"
                                                                    },
                                                                ),
                                                            ]
                                                        )
                                                    ],
                                                    className="mb-2",
                                                    style={"height": "150px"},
                                                ),
                                                width=6,
                                            ),
                                            dbc.Col(
                                                dbc.Card(
                                                    [
                                                        dbc.CardBody(
                                                            [
                                                                html.H5(
                                                                    "Items Below Safety Stock Thresholds",
                                                                    className="card-title",
                                                                    style={
                                                                        "font-size": "0.9rem"
                                                                    },
                                                                ),
                                                                html.H3(
                                                                    "4%",
                                                                    className="text-danger",
                                                                    style={
                                                                        "font-size": "1.2rem"
                                                                    },
                                                                ),
                                                                html.P(
                                                                    "Aim to keep below 4%",
                                                                    className="text-muted",
                                                                    style={
                                                                        "font-size": "0.8rem"
                                                                    },
                                                                ),
                                                            ]
                                                        )
                                                    ],
                                                    className="mb-2",
                                                    style={"height": "150px"},
                                                ),
                                                width=6,
                                            ),
                                            dbc.Col(
                                                dbc.Card(
                                                    [
                                                        dbc.CardBody(
                                                            [
                                                                html.H5(
                                                                    "Promoted Item Availability",
                                                                    className="card-title",
                                                                    style={
                                                                        "font-size": "0.9rem"
                                                                    },
                                                                ),
                                                                html.H3(
                                                                    "99%",
                                                                    className="text-success",
                                                                    style={
                                                                        "font-size": "1.2rem"
                                                                    },
                                                                ),
                                                                html.P(
                                                                    "Higher than overall availability",
                                                                    className="text-muted",
                                                                    style={
                                                                        "font-size": "0.8rem"
                                                                    },
                                                                ),
                                                            ]
                                                        )
                                                    ],
                                                    className="mb-2",
                                                    style={"height": "150px"},
                                                ),
                                                width=6,
                                            ),
                                            dbc.Col(
                                                dbc.Card(
                                                    [
                                                        dbc.CardBody(
                                                            [
                                                                html.H5(
                                                                    "Promoted Items Below Safety Stock Thresholds",
                                                                    className="card-title",
                                                                    style={
                                                                        "font-size": "0.9rem"
                                                                    },
                                                                ),
                                                                html.H3(
                                                                    "2%",
                                                                    className="text-warning",
                                                                    style={
                                                                        "font-size": "1.2rem"
                                                                    },
                                                                ),
                                                                html.P(
                                                                    "Monitor closely",
                                                                    className="text-muted",
                                                                    style={
                                                                        "font-size": "0.8rem"
                                                                    },
                                                                ),
                                                            ]
                                                        )
                                                    ],
                                                    className="mb-2",
                                                    style={"height": "150px"},
                                                ),
                                                width=6,
                                            ),
                                        ]
                                    ),
                                    # On-Time Deliveries
                                    dbc.Card(
                                        [
                                            dbc.CardBody(
                                                [
                                                    html.H5(
                                                        "On-Time Deliveries",
                                                        className="card-title",
                                                        style={"font-size": "0.9rem"},
                                                    ),
                                                    html.Ul(
                                                        [
                                                            html.Li(
                                                                "Delivery 1: On-time",
                                                                className="text-success",
                                                            ),
                                                            html.Li(
                                                                "Delivery 2: Delayed",
                                                                className="text-warning",
                                                            ),
                                                            html.Li(
                                                                "Delivery 3: Late",
                                                                className="text-danger",
                                                            ),
                                                        ],
                                                        style={"font-size": "0.8rem"},
                                                    ),
                                                ]
                                            )
                                        ],
                                        className="mb-2",
                                        style={"height": "150px"},
                                    ),
                                    # Product List
                                    html.H5(
                                        "Product Inventory Details",
                                        className="mt-2",
                                        style={"font-size": "1rem"},
                                    ),
                                    dag.AgGrid(
                                        id="product-inventory-grid",
                                        columnDefs=[
                                            {
                                                "headerName": "Product Name",
                                                "field": "product_name",
                                            },
                                            {
                                                "headerName": "Quantity in Stock",
                                                "field": "quantity_in_stock",
                                            },
                                            {
                                                "headerName": "Low-Stock Alert",
                                                "field": "low_stock_alert",
                                            },
                                        ],
                                        rowData=[
                                            {
                                                "product_name": "Product A",
                                                "quantity_in_stock": 100,
                                                "low_stock_alert": "No",
                                            },
                                            {
                                                "product_name": "Product B",
                                                "quantity_in_stock": 20,
                                                "low_stock_alert": "Yes",
                                            },
                                        ],
                                        style={"height": "150px"},
                                    ),
                                ],
                                className="border p-2 rounded",
                            )
                        ],
                        width=4,
                    ),
                    # Column 3: Employee Management
                    dbc.Col(
                        [
                            html.Div(
                                [
                                    html.H3(
                                        "Staff Performance",
                                        className="text-primary",
                                        style={"font-size": "1.2rem"},
                                    ),
                                    # Employee Metrics
                                    dbc.Card(
                                        [
                                            dbc.CardBody(
                                                [
                                                    html.H5(
                                                        "Staff Present",
                                                        className="card-title",
                                                        style={"font-size": "0.9rem"},
                                                    ),
                                                    html.H3(
                                                        "12/15",
                                                        className="text-info",
                                                        style={"font-size": "1.2rem"},
                                                    ),
                                                    html.P(
                                                        "3 on scheduled leave",
                                                        className="text-muted",
                                                        style={"font-size": "0.8rem"},
                                                    ),
                                                ]
                                            )
                                        ],
                                        className="mb-2",
                                        style={"height": "150px"},
                                    ),
                                    # Performance Graph
                                    dcc.Graph(
                                        id="employee-performance",
                                        figure={
                                            "data": [
                                                {
                                                    "x": [1, 2, 3],
                                                    "y": [4, 2, 5],
                                                    "type": "bar",
                                                    "name": "Performance",
                                                }
                                            ],
                                            "layout": {
                                                "title": "Employee Performance Scores",
                                                "title_font_size": 12,
                                            },
                                        },
                                        style={"height": "200px"},
                                    ),
                                    # Employee Schedule Table
                                    html.H5(
                                        "Today's Schedule",
                                        className="mt-2",
                                        style={"font-size": "1rem"},
                                    ),
                                    dag.AgGrid(
                                        id="schedule-grid",
                                        columnDefs=[
                                            {
                                                "headerName": "Employee",
                                                "field": "employee",
                                            },
                                            {"headerName": "Shift", "field": "shift"},
                                        ],
                                        rowData=[
                                            {"employee": "John D.", "shift": "9AM-5PM"},
                                            {
                                                "employee": "Sarah M.",
                                                "shift": "2PM-10PM",
                                            },
                                        ],
                                        style={"height": "150px"},
                                    ),
                                ],
                                className="border p-2 rounded",
                            )
                        ],
                        width=4,
                    ),
                ],
                className="g-3",
            ),  # Add gap between columns
        ],
        className="g-3",
    ),
    fluid=True,  # Makes the container responsive and full-width
    className="py-2",  # Reduced vertical padding
)
