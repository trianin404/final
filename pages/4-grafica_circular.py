# ciudades_baja_mortalidad.py
import sqlite3
import pandas as pd
from dash import html, dcc, register_page
import plotly.express as px

# ------------------------------------
#  Registro de la página hija
# ------------------------------------
register_page(
    __name__,
    path="/4-grafica_circular",   # Ruta en el navegador
    name="Ciudades con menor mortalidad"  # Nombre que aparecerá en el botón
)

# ------------------------------------
# 1 Conexión a la base de datos
# ------------------------------------
db_path = "datos.db"

def obtener_datos():
    conn = sqlite3.connect(db_path)
    consulta = """
    SELECT 
        d.MUNICIPIO AS Ciudad,
        COUNT(*) AS Total_Muertes
    FROM Muertes m
    JOIN Departamentos d ON m.COD_DANE = d.COD_DANE
    WHERE m.COD_MUNICIPIO LIKE '001'
    GROUP BY d.MUNICIPIO
    ORDER BY Total_Muertes ASC
    LIMIT 10;
    """
    df = pd.read_sql_query(consulta, conn)
    conn.close()
    return df

# ------------------------------------
# 2 Crear gráfico circular (donut)
# ------------------------------------
df = obtener_datos()
fig = px.pie(
    df,
    values="Total_Muertes",
    names="Ciudad",
    title=" 10 Ciudades con menor índice de mortalidad en Colombia (2019)",
    hole=0.4,
    color_discrete_sequence=px.colors.sequential.Tealgrn
)
fig.update_traces(textinfo="percent+label", textposition="inside")

# ------------------------------------
# 3 Layout de la página hija
# ------------------------------------
layout = html.Div(
    style={"fontFamily": "Arial", "padding": "30px"},
    children=[
        html.H2(" Ciudades con menor índice de mortalidad", style={"textAlign": "center"}),
        html.P("Análisis basado en datos oficiales de mortalidad (Se exportaron tablas xlsx a una Base de datos SQLite).",
               style={"textAlign": "center", "color": "gray"}),
        html.Hr(),
        dcc.Graph(figure=fig)
    ]
)
