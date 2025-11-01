# top_causas_muerte.py
import sqlite3
import pandas as pd
from dash import html, dcc, dash_table, register_page

# ------------------------------------
#  Registrar página hija
# ------------------------------------
register_page(
    __name__,
    path="/5-grafica_tabla",         # Ruta URL
    name="Principales causas de muerte"  # Nombre del botón en el menú
)

# ------------------------------------
# 1 Conexión y consulta SQL
# ------------------------------------
db_path = "datos.db"

def obtener_top_causas():
    conn = sqlite3.connect(db_path)
    consulta = """
    SELECT 
        c.COD_MUERTE AS Codigo,
        c.CAUSA_MUERTE AS Causa,
        COUNT(*) AS Total_Casos
    FROM Muertes m
    JOIN Codigo_Muerte c ON m.COD_MUERTE = c.COD_MUERTE
    GROUP BY  Causa
    ORDER BY Total_Casos DESC
    LIMIT 10;
    """
    df = pd.read_sql_query(consulta, conn)
    conn.close()
    return df

# Obtener datos
df = obtener_top_causas()

# ------------------------------------
# 2 Layout de la página hija
# ------------------------------------
layout = html.Div(
    style={"fontFamily": "Arial", "padding": "40px"},
    children=[
        html.H2("Top 10 causas de muerte en Colombia", style={"textAlign": "center"}),
        html.P(
            "Análisis basado en datos oficiales de mortalidad (Se exportaron tablas xlsx a una Base de datos SQLite).",
            style={"textAlign": "center", "color": "gray", "fontSize": "14px"}
        ),
        html.Hr(),

        dash_table.DataTable(
            columns=[
                {"name": "Código", "id": "Codigo"},
                {"name": "Causa de Muerte", "id": "Causa"},
                {"name": "Total de Casos", "id": "Total_Casos"},
            ],
            data=df.to_dict("records"),
            style_table={"width": "80%", "margin": "auto"},
            style_header={
                "backgroundColor": "#1a5276",
                "color": "white",
                "fontWeight": "bold",
                "textAlign": "center"
            },
            style_cell={
                "textAlign": "center",
                "padding": "8px",
                "whiteSpace": "normal",
            },
            style_data_conditional=[
                {"if": {"row_index": "odd"}, "backgroundColor": "#f2f2f2"},
            ],
            page_size=10
        ),

        html.Br(),

    ]
)
