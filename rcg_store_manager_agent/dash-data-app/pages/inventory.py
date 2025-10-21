import dash
from dash import html
import dash_bootstrap_components as dbc

dash.register_page(
    __name__,
    path="/inventory",
    name="Inventory",
    order=2,  # This will make it appear second
)

# Define the layout for Page 2
layout = html.Div(
    [html.H1("Page 2"), html.P("This is another page in your multi-page Dash app.")]
)
