from dash import Input, Output, callback
import plotly.express as px
import pandas as pd
from data_loader import df

def register_callbacks(app):
    @app.callback(
        Output("output-container", "children"),
        [Input(f"btn-{subject}", "n_clicks") for subject in df['Subject Name'].unique()]
    )
    def update_graph(*args):
        ctx = dash.callback_context
        if not ctx.triggered:
            return "Click a button to view details"
        button_id = ctx.triggered[0]['prop_id'].split('.')[0]
        subject = button_id.replace("btn-", "")
        filtered_df = df[df["Subject Name"] == subject]

        fig = px.histogram(filtered_df, x="Grade", title=f"Grade Distribution for {subject}")

        return dcc.Graph(figure=fig)