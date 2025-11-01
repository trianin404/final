import dash
from dash import html

dash.register_page(
    __name__,
    path="/",  # Página raíz (inicio)
    name="Inicio"
)

layout = html.Div(
    style={"textAlign": "center", "padding": "50px"},
    children=[
        html.H1("Bienvenido al Dashboard de Mortalidad en Colombia 2019"),
        html.P("Selecciona uno de los análisis disponibles en el menú superior para comenzar."),
        html.Img(
            #src="https://cdn-icons-png.flaticon.com/512/2991/2991148.png", #para imagenes en interner
            src="/assets/logo.png",
            style={"width": "150px", "marginTop": "20px"}
        ),
        html.H2("Cesar Augusto Triana Chitiva"),
        html.H2("Maestria en inteligencia Artificial"),
        html.H2("Docente: Cristian Bermudez"),
        html.H2("grupo I"),
        html.H2("2025"),
    ]
)
