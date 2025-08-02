from dash import dcc, html

def create_layout(subjects):
    return html.Div([
        html.H1("Student Dashboard"),
        html.H3("Select a Subject"),
        html.Div([
            html.Button(subject, id=f"btn-{subject}", n_clicks=0, style={'margin': '5px'}) 
            for subject in subjects
        ]),
        html.Div(id="output-container")
    ])