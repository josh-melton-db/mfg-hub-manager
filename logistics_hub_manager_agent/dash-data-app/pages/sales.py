import dash
import dash_bootstrap_components as dbc
from dash import html
import json


dash.register_page(__name__, path="/on-time-delivery", order=1)

# Define the layout for On-Time Delivery page
layout = dbc.Container(
    [html.H1("On-Time Delivery Metrics"), html.P("Track and manage on-time delivery performance metrics and targets.")],
    fluid=True,
)
