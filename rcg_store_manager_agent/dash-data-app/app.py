import os
from databricks import sql
import pandas as pd
import dash
from dash import html, Input, Output, State
import dash_bootstrap_components as dbc
from databricks.sdk.core import Config

# from dash_labs import print_registry
import yaml
from utils.databricks import sqlQuery
from callbacks import register_callbacks
import plotly.express as px
from dash import dcc

print("Starting application...")

# Load the app.yaml file
with open("app.yaml", "r") as file:
    config = yaml.safe_load(file)

# Set environment variables
env_variables = config.get("env", {})
if isinstance(env_variables, dict):
    for key, value in env_variables.items():
        os.environ[key] = value
elif isinstance(env_variables, list):
    for env_var in env_variables:
        key = env_var.get("name")
        value = env_var.get("value")
        if key and value:
            os.environ[key] = value

# Ensure environment variables are set correctly
for env_var in config.get("env", []):
    var_name = env_var.get("name")
    var_value = env_var.get("value")
    assert os.getenv(var_name), f"{var_name} must be set in app.yaml."
    print(f"{var_name} found:", os.getenv(var_name))


# Fetch the data
try:
    print("Executing SQL query...")
    data = sqlQuery("SELECT * FROM samples.nyctaxi.trips LIMIT 5000")
    print(f"Data shape: {data.shape}")
    print(f"Data columns: {data.columns}")
except Exception as e:
    print(f"An error occurred in querying data: {str(e)}")
    print("Full error details:", e)  # Print full error details
    data = pd.DataFrame()


# Initialize the Dash app with Bootstrap styling
app = dash.Dash(
    __name__,
    external_stylesheets=[
        dbc.themes.BOOTSTRAP,
        "https://use.fontawesome.com/releases/v6.4.0/css/all.css",  # Font Awesome icons
    ],
    use_pages=True,
    suppress_callback_exceptions=True,
)

# Register all callbacks
register_callbacks(app)

# Add this callback for mobile responsiveness
@app.callback(
    Output("navbar-collapse", "is_open"),
    [Input("navbar-toggler", "n_clicks")],
    [State("navbar-collapse", "is_open")],
)
def toggle_navbar_collapse(n, is_open):
    if n:
        return not is_open
    return is_open


navbar = dbc.Navbar(
    dbc.Container(
        [
            # Logo/Brand section
            dbc.NavbarBrand(
                [
                    html.I(className="fas fa-chart-line me-2"),  # Font Awesome icon
                    "Store Operations",
                ],
                className="ms-2",
                style={"fontSize": "1.5rem"},
            ),
            # Responsive toggle button for mobile
            dbc.NavbarToggler(id="navbar-toggler", n_clicks=0),
            # Navigation items
            dbc.Collapse(
                dbc.Nav(
                    [
                        dbc.NavItem(
                            dbc.NavLink(
                                page["name"],
                                href=page["path"],
                                active="exact",
                                className="px-3",  # Add padding to nav links
                                style={
                                    "borderRadius": "5px",
                                    "margin": "0 5px",
                                    "transition": "all 0.3s ease",
                                },
                            )
                        )
                        for page in sorted(
                            dash.page_registry.values(),
                            key=lambda x: x.get("order", float("inf")),
                        )
                        if page["module"] != "pages.not_found_404"
                    ],
                    navbar=True,
                    className="ms-auto align-items-center",
                ),
                id="navbar-collapse",
                navbar=True,
            ),
        ],
        fluid=True,
    ),
    color="white",
    light=True,
    className="shadow-sm mb-5",
    style={"borderBottom": "1px solid #eee", "minHeight": "70px"},
)


# Define the layout
app.layout = dbc.Container(
    [navbar, dash.page_container],
    className="dbc",
    fluid=True,
    style={"paddingTop": "0px"},
)


if __name__ == "__main__":
    print("Starting server...")
    print("Running server...")
    app.run_server(debug=True)
    # print_registry()  # This will print out all registered pages and their details.
