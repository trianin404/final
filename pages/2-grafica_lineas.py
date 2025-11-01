import sqlite3
import pandas as pd
from dash import dcc, html, register_page
import plotly.express as px

# Registrar la página hija
register_page(__name__, path="/2-grafica_lineas", name="Muertes Mensuales")

# Conexión a la base de datos SQLite
conn = sqlite3.connect("datos.db")
query = """
SELECT 
    MES,
    COUNT(*) AS total_muertes
FROM Muertes
WHERE AÑO = '2019'
GROUP BY MES
ORDER BY CAST(MES AS INTEGER);
"""
df = pd.read_sql_query(query, conn)
conn.close()

# Crear gráfico de líneas con Plotly
fig = px.line(
    df,
    x="MES",
    y="total_muertes",
    markers=True,
    line_shape="spline",
    title="Total de muertes por mes en Colombia - 2019",
    labels={"MES": "Mes", "total_muertes": "Total de muertes"},
)

fig.update_layout(
    xaxis=dict(
        tickmode="array",
        tickvals=list(range(1, 13)),
        ticktext=[
            "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
        ],
    ),
    template="plotly_white"
)

# Layout de la página hija
layout = html.Div(
    style={"fontFamily": "Arial", "padding": "30px"},
    children=[
        html.H2("Mortalidad Mensual en Colombia (2019)", style={"textAlign": "center"}),
        html.P("Gráfico de líneas con la evolución mensual del número total de muertes.",
               style={"textAlign": "center"}),
        html.P(
            "Análisis basado en datos oficiales de mortalidad (Se exportaron tablas xlsx a una Base de datos SQLite).",
              style={"textAlign": "center", "color": "gray"}),
        html.Hr(),
        dcc.Graph(figure=fig)
    ]
)