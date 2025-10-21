import dash
from dash import html
from dash import dcc
import json


dash.register_page(
    __name__,
    path="/employees",
    name="Employees",
    order=3,  # This will make it appear fourth
)


# Define the layout for Page 1
layout = html.Div(
    [
        html.H1("Page 3"),
        dcc.Dropdown(
            options=[
                {"label": "Option 1", "value": "OPT1"},
                {"label": "Option 2", "value": "OPT2"},
            ],
            id="dropdown-page-1",
        ),
        html.Div(id="output-page-1"),
    ]
)
