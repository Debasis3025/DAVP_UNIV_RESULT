import dash
from dash import Dash
from data_loader import df
from layout import create_layout
from callbacks import register_callbacks

app = Dash(__name__)
app.layout = create_layout(df['Subject Name'].unique())

register_callbacks(app)

if __name__ == "__main__":
    app.run_server(debug=True)