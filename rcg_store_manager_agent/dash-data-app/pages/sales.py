import dash
import dash_bootstrap_components as dbc
from dash import html
import json


dash.register_page(__name__, path="/sales", order=1)

# Define the layout for Page 2
layout = dbc.Container(
    [html.H1("Page 1"), html.P("This is another page in your multi-page Dash app.")],
    fluid=True,
)
