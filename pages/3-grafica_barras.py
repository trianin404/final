import sqlite3
import pandas as pd
from dash import dcc, html, register_page
import plotly.express as px

#  Registrar esta página (nombre y ruta amigable)
register_page(
    __name__,
    path="/3-grafica_barras",
    name="Ciudades más violentas"
)

# 1 Conexión a la base de datos SQLite
conn = sqlite3.connect("datos.db")

# 2 Consulta SQL: homicidios por ciudad en 2019
query = """
SELECT 
    d.MUNICIPIO AS Ciudad,
    COUNT(*) AS Total_Homicidios
FROM Muertes m, Departamentos d
JOIN Codigo_Muerte c ON m.COD_MUERTE = c.COD_MUERTE
WHERE c.CODIGO_MUERTE_GENERAL LIKE 'X95%'
  AND m.COD_DANE = d.COD_DANE
GROUP BY Ciudad
ORDER BY Total_Homicidios DESC
LIMIT 5;
"""
df = pd.read_sql_query(query, conn)
conn.close()

# 3 Crear gráfico con Plotly
fig = px.bar(
    df,
    x="Ciudad",
    y="Total_Homicidios",
    color="Total_Homicidios",
    color_continuous_scale="Reds",
    text_auto=True,
    title="Top 5 ciudades más violentas de Colombia (Homicidios por arma de fuego, 2019)",
    labels={"Ciudad": "Ciudad", "Total_Homicidios": "Total de homicidios"}
)
fig.update_layout(
    xaxis_title="Ciudad",
    yaxis_title="Total de homicidios",
    template="plotly_white"
)

# 4 Layout de la página
layout = html.Div(
    style={"fontFamily": "Arial", "padding": "30px"},
    children=[
        html.H2(" Ciudades más violentas de Colombia (2019)", style={"textAlign": "center"}),
        html.P("Basado en homicidios por armas de fuego (códigos X95).", style={"textAlign": "center"}),
        html.P("Análisis basado en datos oficiales de mortalidad (Se exportaron tablas xlsx a una Base de datos SQLite).",
               style={"textAlign": "center", "color": "gray"}),
        html.Hr(),
        dcc.Graph(figure=fig)
    ]
)