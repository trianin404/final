# muertes_sexo_departamento.py
import sqlite3
import pandas as pd
from dash import html, dcc, register_page
import plotly.express as px

# ----------------------------------------------------
#  Registrar la página hija
# ----------------------------------------------------
register_page(
    __name__,
    path="/6-grafica_barra_apiladas",      # Ruta en el navegador
    name="Muertes por Sexo y Departamento"  # Nombre visible en botón o menú
)

# ----------------------------------------------------
# 1 Conexión y consulta SQL
# ----------------------------------------------------
db_path = "datos.db"

def obtener_datos():
    conn = sqlite3.connect(db_path)
    consulta = """
    SELECT 
        d.DEPARTAMENTO AS Departamento,
        m.SEXO AS Sexo,
        COUNT(*) AS Total_Muertes
    FROM Muertes m
    JOIN Departamentos d ON m.COD_DANE = d.COD_DANE
    WHERE m.SEXO IS NOT NULL AND d.DEPARTAMENTO IS NOT NULL
    GROUP BY d.DEPARTAMENTO, m.SEXO
    ORDER BY d.DEPARTAMENTO;
    """
    df = pd.read_sql_query(consulta, conn)
    conn.close()
    return df

df = obtener_datos()

# ----------------------------------------------------
# 2  Limpieza y etiquetas legibles
# ----------------------------------------------------
df["Sexo"] = df["Sexo"].astype(str).replace({
    "1": "Hombres",
    "2": "Mujeres",
    "3": "No especificado"
})

df["Departamento"] = df["Departamento"].replace({
    "ARCHIPIÉLAGO DE SAN ANDRÉS, PROVIDENCIA Y SANTA CATALINA": "SAN ANDRÉS Y PROVIDENCIA"
}).str.strip()

# ----------------------------------------------------
# 3 Ordenar departamentos por total de muertes
# ----------------------------------------------------
df_totales = df.groupby("Departamento", as_index=False)["Total_Muertes"].sum()
orden = df_totales.sort_values("Total_Muertes", ascending=False)["Departamento"]
df["Departamento"] = pd.Categorical(df["Departamento"], categories=orden, ordered=True)

# ----------------------------------------------------
# 4 Crear gráfico con Plotly
# ----------------------------------------------------
fig = px.bar(
    df,
    x="Departamento",
    y="Total_Muertes",
    color="Sexo",
    title="Comparación del total de muertes por sexo en cada departamento (Colombia, 2019)",
    labels={"Total_Muertes": "Total de Muertes", "Departamento": "Departamento", "Sexo": "Sexo"},
    barmode="group",
    category_orders={"Departamento": orden.tolist()}
)

fig.update_layout(
    xaxis_tickangle=-60,
    xaxis_tickfont=dict(size=10),
    plot_bgcolor="white",
    paper_bgcolor="white",
    font=dict(size=12),
    margin=dict(b=180, t=80),
    legend=dict(
        title="Sexo",
        orientation="v",
        y=0.5,
        x=1.05,
        xanchor="left",
        bgcolor="rgba(255,255,255,0.8)",
        bordercolor="lightgray",
        borderwidth=1
    ),
)

# ----------------------------------------------------
# 5 Layout de la página hija
# ----------------------------------------------------
layout = html.Div(
    style={"fontFamily": "Arial", "padding": "40px"},
    children=[
        html.H2("️Muertes por Sexo y Departamento", style={"textAlign": "center"}),
        html.P(
            "Análisis comparativo del total de muertes por sexo en cada departamento de Colombia (2019).",
            style={"textAlign": "center", "color": "gray"}
        ),
        html.P(
            "Análisis basado en datos oficiales de mortalidad (Se exportaron tablas xlsx a una Base de datos SQLite).",
            style={"textAlign": "center", "color": "gray", "fontSize": "14px"}
        ),
        html.Hr(),
        dcc.Graph(figure=fig),

    ]
)

