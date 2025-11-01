# histograma_edad.py
import sqlite3
import pandas as pd
from dash import html, dcc, register_page
import plotly.express as px

# -----------------------------------
# 1 Registro de la página hija
# -----------------------------------
register_page(
    __name__,
    path="/7-grafica_Histograma",          # Ruta en el navegador
    name="Muertes por Grupo de Edad"  # Nombre visible en el botón
)

# -----------------------------------
# 1 Conexión y consulta SQL
# -----------------------------------
db_path = "datos.db"

def obtener_datos():
    conn = sqlite3.connect(db_path)
    consulta = """
    SELECT 
        GRUPO_EDAD1 AS Grupo_Edad,
        COUNT(*) AS Total_Muertes
    FROM Muertes
    WHERE AÑO = '2019' AND GRUPO_EDAD1 IS NOT NULL
    GROUP BY GRUPO_EDAD1
    ORDER BY CAST(GRUPO_EDAD1 AS INTEGER);
    """
    df = pd.read_sql_query(consulta, conn)
    conn.close()
    return df

df = obtener_datos()

# -----------------------------------
# 2 Crear gráfico de barras
# -----------------------------------
fig = px.bar(
    df,
    x="Grupo_Edad",
    y="Total_Muertes",
    text="Total_Muertes",
    title="Distribución de muertes por grupo de edad (Colombia, 2019)",
    labels={"Grupo_Edad": "Grupo de Edad", "Total_Muertes": "Total de Muertes"},
    color_discrete_sequence=["#1f77b4"]
)

fig.update_traces(
    textposition="outside",
    opacity=0.9
)

fig.update_layout(
    xaxis_tickangle=-45,
    plot_bgcolor="white",
    paper_bgcolor="white",
    font=dict(size=13),
    title_x=0.5
)

# -----------------------------------
# 3 Layout de la página hija
# -----------------------------------
layout = html.Div(
    style={"fontFamily": "Arial", "padding": "40px"},
    children=[
        html.H2("Distribución de Muertes por Grupo de Edad", style={"textAlign": "center"}),
        html.P("Basado en los datos oficiales de mortalidad en Colombia (2019).",
               style={"textAlign": "center", "color": "gray"}),
        html.P(
            "Análisis basado en datos oficiales de mortalidad (Se exportaron tablas xlsx a una Base de datos SQLite).",
            style={"textAlign": "center", "color": "gray", "fontSize": "14px"}
        ),
        html.Hr(),

        dcc.Graph(figure=fig),

    ]
)

