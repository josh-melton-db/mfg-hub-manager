import dash
from dash import html
import dash_bootstrap_components as dbc

dash.register_page(
    __name__,
    path="/packages",
    name="Package Tracking",
    order=2,  # This will make it appear second
)

# Define the layout for Package Tracking page
layout = html.Div(
    [html.H1("Package Tracking"), html.P("Monitor package inventory and throughput across distribution hubs.")]
)
