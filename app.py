from dash import Dash, html, dcc
import dash

# Inicializar app principal
app = Dash(__name__, use_pages=True)
app.title = "Dashboard de Mortalidad - Colombia"

# Estilos de botones
button_style = {
    "width": "150px",
    "height": "55px",
    "margin": "10px",
    "border": "none",
    "borderRadius": "10px",
    "backgroundColor": "#0074D9",
    "color": "white",
    "fontSize": "14px",
    "cursor": "pointer",
    "transition": "0.3s",
}

# Layout principal
app.layout = html.Div([
    html.H1("📊 Dashboard de Mortalidad en Colombia 2019",
            style={"textAlign": "center", "marginBottom": "20px"}),

    html.Div([
        html.H3("Selecciona un análisis:", style={"textAlign": "center"}),

        html.Div([
            dcc.Link(html.Button("Mapa", style=button_style),
                     href="/1-mapa",
                     style={"textDecoration": "none"}),

            dcc.Link(html.Button("Gráfica líneas", style=button_style),
                     href="/2-grafica_lineas",
                     style={"textDecoration": "none"}),

            dcc.Link(html.Button("Gráfica barras", style=button_style),
                     href="/3-grafica_barras",
                     style={"textDecoration": "none"}),

            dcc.Link(html.Button("Gráfico circular", style=button_style),
                     href="/4-grafica_circular",
                     style={"textDecoration": "none"}),

            dcc.Link(html.Button("Tabla", style=button_style),
                     href="/5-grafica_tabla",
                     style={"textDecoration": "none"}),

            dcc.Link(html.Button("Gráfico barras apiladas", style=button_style),
                     href="/6-grafica_barra_apiladas",
                     style={"textDecoration": "none"}),

            dcc.Link(html.Button("Histograma", style=button_style),
                     href="/7-grafica_Histograma",
                     style={"textDecoration": "none"}),
        ], style={"display": "flex", "flexWrap": "wrap", "justifyContent": "center"}),

    ], style={"padding": "20px"}),

    html.Hr(),

    # Contenedor de las páginas hijas
    dash.page_container
])

if __name__ == "__main__":
    print("🌎 Abre tu navegador en http://127.0.0.1:8050")
    app.run(debug=True)


