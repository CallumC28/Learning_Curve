import os
import pandas as pd
import plotly.express as px
import dash
from dash import dcc, html
from dash.dependencies import Input, Output

# Ensure working directory is correct
print(os.getcwd())  # Check current working directory
# Change to the directory containing the script and CSV file if necessary
# os.chdir('path/to/your/directory')

# Load data
df = pd.read_csv('C:\\Users\\cccin\\Desktop\\Portfolio_C\\PYTHON\\Dashboard\\sample_data.csv')
 # Update this path if necessary

# Initialize Dash app
app = dash.Dash(__name__)

# Define dark mode color scheme
colors = {
    'background': '#000000',
    'text': '#FFFFFF',
    'dropdown_text': '#000000',  # Dropdown menu text color
    'accent': '#007BFF'
}

# Define layout
app.layout = html.Div(style={'backgroundColor': colors['background'], 'color': colors['text'], 'fontFamily': 'Arial, sans-serif'}, children=[
    html.H1(
        children='Data Visualization Dashboard',
        style={
            'textAlign': 'center',
            'marginBottom': '30px',
            'marginTop': '30px'
        }
    ),
    dcc.Graph(
        id='line-plot',
        style={'width': '100%', 'height': '70vh'}  # Set width and height to fill available space
    ),
    dcc.Dropdown(
        id='dropdown',
        options=[
            {'label': 'Sales', 'value': 'Sales'},
            {'label': 'Expenses', 'value': 'Expenses'}
        ],
        value='Sales',
        clearable=False,
        style={'color': colors['dropdown_text'], 'width': '50%', 'margin': 'auto', 'marginBottom': '20px'}
    )
])

# Define callback to update graph
@app.callback(
    Output('line-plot', 'figure'),
    [Input('dropdown', 'value')]
)
def update_graph(selected_value):
    fig = px.line(df, x='Date', y=selected_value, title=f'{selected_value} Over Time')
    return fig.update_layout(
        plot_bgcolor=colors['background'],
        paper_bgcolor=colors['background'],
        font_color=colors['text'],
        title={'font': {'color': colors['text']}}
    )

# Run app
if __name__ == '__main__':
    app.run_server(debug=True)


    #After running the file go to http://127.0.0.1:8050/ to see the dashboard
