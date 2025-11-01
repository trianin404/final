import sqlite3
import pandas as pd
from dash import html, dcc, register_page
import plotly.express as px
import json

# Registrar la página
register_page(__name__, path="/1-mapa", name="Mapa de muertes")

# 1. Conexión a la base de datos
conn = sqlite3.connect("datos.db")

query = """
SELECT 
    d.DEPARTAMENTO AS Departamento,
    COUNT(*) AS Total_Muertes
FROM Muertes m
JOIN Departamentos d ON m.COD_DANE = d.COD_DANE
GROUP BY d.DEPARTAMENTO
ORDER BY Total_Muertes DESC;
"""
df = pd.read_sql_query(query, conn)
conn.close()

# 2. Cargar el GeoJSON local
with open('assets/colombia_departamentos.json', encoding='utf-8') as f:
    geojson = json.load(f)

# 3. Crear la figura
fig = px.choropleth(
    df,
    geojson=geojson,
    locations="Departamento",
    featureidkey="properties.NOMBRE_DPT",
    color="Total_Muertes",
    color_continuous_scale="Reds",
    title="Distribución de Muertes por Departamento en Colombia (2019)",
)

fig.update_layout(
    width=1000,
    height=600,
    margin={"r": 0, "t": 50, "l": 0, "b": 0},
)
fig.update_geos(fitbounds="locations", visible=False)

# 4. Layout de la página
layout = html.Div(
    style={"fontFamily": "Arial", "padding": "30px"},
    children=[
        html.H2("Mapa: Distribución Total de Muertes por Departamento - 2019",
                style={"textAlign": "center"}),
        html.P("Análisis basado en datos oficiales de mortalidad (Se exportaron tablas xlsx a una Base de datos SQLite).",
               style={"textAlign": "center", "color": "gray"}),
        html.Hr(),

        dcc.Graph(figure=fig)
    ]
)