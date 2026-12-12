# app.py

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ---------------------------------------------------------
# Configuración general
# ---------------------------------------------------------
st.set_page_config(
    page_title="Rock Colombia | Dashboard",
    page_icon="🎸",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------
# Estilos visuales
# ---------------------------------------------------------
st.markdown(
    """
    <style>
        .main {
            background-color: #0e1117;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        h1, h2, h3 {
            color: #ffffff;
        }

        .dashboard-subtitle {
            color: #b8c1cc;
            font-size: 1.15rem;
            margin-top: -12px;
            margin-bottom: 25px;
        }

        [data-testid="stMetric"] {
            background-color: #171b24;
            border: 1px solid #303746;
            border-radius: 12px;
            padding: 14px;
        }

        [data-testid="stMetricValue"] {
            color: #ffffff;
        }

        [data-testid="stSidebar"] {
            background-color: #151922;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# Carga de datos
# ---------------------------------------------------------
RUTA_DATOS = Path("data/datos.csv")


@st.cache_data
def cargar_datos(ruta: str) -> pd.DataFrame:
    """Carga y prepara el conjunto de datos."""
    df = pd.read_csv(ruta)

    # Limpieza de nombres de columnas
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Conversión de fechas
    columnas_fecha = [
        "fecha_ingreso_spotify_co",
        "fecha_ultimo_lanzamiento",
        "fecha_pico_popularidad",
    ]

    for columna in columnas_fecha:
        if columna in df.columns:
            df[columna] = pd.to_datetime(df[columna], errors="coerce")

    # Conversión de columnas numéricas
    columnas_numericas = [
        "anio_formacion",
        "oyentes_mensuales_colombia",
        "seguidores_spotify",
        "popularidad_spotify",
        "reproducciones_totales_millones",
        "canciones_top50_colombia",
        "albumes_publicados",
        "canciones_en_spotify",
        "bpm_promedio",
        "duracion_promedio_min",
        "energia",
        "valencia",
        "bailabilidad",
        "pct_oyentes_18_34",
        "pct_oyentes_hombres",
        "conciertos_colombia_2015_2026",
    ]

    for columna in columnas_numericas:
        if columna in df.columns:
            df[columna] = pd.to_numeric(df[columna], errors="coerce")

    return df


if not RUTA_DATOS.exists():
    st.error(
        "No se encontró el archivo `data/datos.csv`. "
        "Verifica que la carpeta `data` exista y contenga el archivo."
    )
    st.stop()


df = cargar_datos(str(RUTA_DATOS))

if df.empty:
    st.warning("El archivo CSV no contiene registros.")
    st.stop()


# ---------------------------------------------------------
# Encabezado
# ---------------------------------------------------------
st.title("🎸 Rock en Colombia: artistas, popularidad y audiencia")
st.markdown(
    """
    <div class="dashboard-subtitle">
        Explora el universo del rock, analiza sus subgéneros y descubre
        qué artistas conquistan las plataformas digitales 🤘📊
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# Funciones auxiliares
# ---------------------------------------------------------
def opciones_columna(nombre_columna: str) -> list:
    """Devuelve valores únicos ordenados de una columna."""
    if nombre_columna not in df.columns:
        return []

    valores = (
        df[nombre_columna]
        .dropna()
        .astype(str)
        .sort_values()
        .unique()
        .tolist()
    )
    return valores


def filtrar_multiseleccion(dataframe: pd.DataFrame, columna: str, seleccion: list):
    """Aplica un filtro multiselección si existen valores seleccionados."""
    if columna in dataframe.columns and seleccion:
        return dataframe[dataframe[columna].astype(str).isin(seleccion)]

    return dataframe


# ---------------------------------------------------------
# Barra lateral: filtros
# ---------------------------------------------------------
st.sidebar.header("🎛️ Filtros del dashboard")

st.sidebar.caption(
    "Selecciona uno o varios valores para actualizar todos los gráficos."
)

df_filtrado = df.copy()

# Dropdown de subgénero
if "subgenero" in df.columns:
    subgeneros = opciones_columna("subgenero")
    subgeneros_seleccionados = st.sidebar.multiselect(
        "🎼 Subgénero",
        options=subgeneros,
        default=[],
    )
    df_filtrado = filtrar_multiseleccion(
        df_filtrado,
        "subgenero",
        subgeneros_seleccionados,
    )

# Dropdown de país
if "pais_origen" in df.columns:
    paises = opciones_columna("pais_origen")
    paises_seleccionados = st.sidebar.multiselect(
        "🌎 País de origen",
        options=paises,
        default=[],
    )
    df_filtrado = filtrar_multiseleccion(
        df_filtrado,
        "pais_origen",
        paises_seleccionados,
    )

# Dropdown de tipo de acto
if "tipo_acto" in df.columns:
    tipos_acto = opciones_columna("tipo_acto")
    tipos_acto_seleccionados = st.sidebar.multiselect(
        "🎤 Tipo de acto",
        options=tipos_acto,
        default=[],
    )
    df_filtrado = filtrar_multiseleccion(
        df_filtrado,
        "tipo_acto",
        tipos_acto_seleccionados,
    )

# Dropdown de idioma
if "idioma_principal" in df.columns:
    idiomas = opciones_columna("idioma_principal")
    idiomas_seleccionados = st.sidebar.multiselect(
        "🗣️ Idioma principal",
        options=idiomas,
        default=[],
    )
    df_filtrado = filtrar_multiseleccion(
        df_filtrado,
        "idioma_principal",
        idiomas_seleccionados,
    )

# Checkbox de artistas activos
if "activo_actualmente" in df.columns:
    solo_activos = st.sidebar.checkbox(
        "✅ Mostrar solo artistas activos",
        value=False,
    )

    if solo_activos:
        df_filtrado = df_filtrado[
            df_filtrado["activo_actualmente"].astype(str).str.lower().isin(
                ["sí", "si", "true", "1", "yes"]
            )
        ]

# Checkbox de artistas verificados
if "artista_verificado" in df.columns:
    solo_verificados = st.sidebar.checkbox(
        "🔵 Mostrar solo artistas verificados",
        value=False,
    )

    if solo_verificados:
        df_filtrado = df_filtrado[
            df_filtrado["artista_verificado"].astype(str).str.lower().isin(
                ["sí", "si", "true", "1", "yes"]
            )
        ]

# Filtro opcional por rango de popularidad
if "popularidad_spotify" in df.columns:
    popularidad_minima = int(
        df["popularidad_spotify"].dropna().min()
    )
    popularidad_maxima = int(
        df["popularidad_spotify"].dropna().max()
    )

    if popularidad_minima < popularidad_maxima:
        rango_popularidad = st.sidebar.slider(
            "⭐ Rango de popularidad en Spotify",
            min_value=popularidad_minima,
            max_value=popularidad_maxima,
            value=(popularidad_minima, popularidad_maxima),
        )

        df_filtrado = df_filtrado[
            df_filtrado["popularidad_spotify"].between(
                rango_popularidad[0],
                rango_popularidad[1],
            )
        ]


# ---------------------------------------------------------
# Indicadores principales
# ---------------------------------------------------------
st.subheader("📌 Resumen del conjunto filtrado")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Artistas",
        f"{len(df_filtrado):,}".replace(",", "."),
    )

with col2:
    if "popularidad_spotify" in df_filtrado.columns:
        promedio_popularidad = df_filtrado["popularidad_spotify"].mean()
        st.metric(
            "Popularidad promedio",
            f"{promedio_popularidad:.1f}",
        )
    else:
        st.metric("Popularidad promedio", "N/D")

with col3:
    if "oyentes_mensuales_colombia" in df_filtrado.columns:
        oyentes_totales = df_filtrado[
            "oyentes_mensuales_colombia"
        ].sum()

        st.metric(
            "Oyentes mensuales",
            f"{oyentes_totales / 1_000_000:.2f} M",
        )
    else:
        st.metric("Oyentes mensuales", "N/D")

with col4:
    if "reproducciones_totales_millones" in df_filtrado.columns:
        reproducciones = df_filtrado[
            "reproducciones_totales_millones"
        ].sum()

        st.metric(
            "Reproducciones acumuladas",
            f"{reproducciones:,.1f} M".replace(",", "."),
        )
    else:
        st.metric("Reproducciones acumuladas", "N/D")


st.markdown("---")


# ---------------------------------------------------------
# Vista previa interactiva del DataFrame
# ---------------------------------------------------------
mostrar_previsualizacion = st.checkbox(
    "👀 Mostrar vista previa interactiva de los datos filtrados",
    value=True,
)

if mostrar_previsualizacion:
    st.subheader("🔎 Vista previa de los datos")

    cantidad_filas = st.slider(
        "Cantidad de filas a mostrar",
        min_value=5,
        max_value=10,
        value=5,
    )

    st.dataframe(
        df_filtrado.head(cantidad_filas),
        use_container_width=True,
        hide_index=True,
    )


# ---------------------------------------------------------
# Validación de datos filtrados
# ---------------------------------------------------------
if df_filtrado.empty:
    st.warning(
        "No hay datos que coincidan con los filtros seleccionados. "
        "Prueba con una selección diferente."
    )
    st.stop()


# ---------------------------------------------------------
# Configuración común de gráficos
# ---------------------------------------------------------
template_grafico = "plotly_dark"

configuracion_grafico = {
    "displaylogo": False,
    "responsive": True,
}


# ---------------------------------------------------------
# Gráfico 1: barras por subgénero
# ---------------------------------------------------------
st.subheader("📊 Popularidad promedio por subgénero")

if {
    "subgenero",
    "popularidad_spotify",
}.issubset(df_filtrado.columns):

    datos_barras = (
        df_filtrado.groupby("subgenero", as_index=False)
        .agg(
            popularidad_promedio=("popularidad_spotify", "mean"),
            cantidad_artistas=("subgenero", "size"),
        )
        .sort_values("popularidad_promedio", ascending=True)
    )

    figura_barras = px.bar(
        datos_barras,
        x="popularidad_promedio",
        y="subgenero",
        orientation="h",
        color="popularidad_promedio",
        text="popularidad_promedio",
        hover_data=["cantidad_artistas"],
        labels={
            "popularidad_promedio": "Popularidad promedio",
            "subgenero": "Subgénero",
            "cantidad_artistas": "Cantidad de artistas",
        },
        color_continuous_scale="Turbo",
        template=template_grafico,
        title="¿Qué subgéneros tienen mayor popularidad?",
    )

    figura_barras.update_traces(
        texttemplate="%{text:.1f}",
        textposition="outside",
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Popularidad promedio: %{x:.1f}<br>"
            "Artistas: %{customdata[0]}<extra></extra>"
        ),
    )

    figura_barras.update_layout(
        height=520,
        coloraxis_showscale=False,
        margin=dict(l=20, r=20, t=70, b=20),
        xaxis_title="Popularidad promedio en Spotify",
        yaxis_title="",
    )

    st.plotly_chart(
        figura_barras,
        use_container_width=True,
        config=configuracion_grafico,
    )
else:
    st.info(
        "No existen las columnas necesarias para construir el gráfico de barras."
    )


# ---------------------------------------------------------
# Gráficos 2 y 3
# ---------------------------------------------------------
columna_grafico_2, columna_grafico_3 = st.columns(2)


# ---------------------------------------------------------
# Gráfico 2: Pie chart por país de origen
# ---------------------------------------------------------
with columna_grafico_2:
    st.subheader("🌎 Artistas por país de origen")

    if "pais_origen" in df_filtrado.columns:
        datos_paises = (
            df_filtrado["pais_origen"]
            .value_counts()
            .reset_index()
        )

        datos_paises.columns = ["pais_origen", "cantidad_artistas"]

        figura_pie = px.pie(
            datos_paises,
            names="pais_origen",
            values="cantidad_artistas",
            hole=0.45,
            color_discrete_sequence=px.colors.qualitative.Bold,
            template=template_grafico,
            title="Distribución geográfica",
        )

        figura_pie.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hovertemplate=(
                "<b>%{label}</b><br>"
                "Artistas: %{value}<br>"
                "Proporción: %{percent}<extra></extra>"
            ),
        )

        figura_pie.update_layout(
            height=500,
            margin=dict(l=10, r=10, t=70, b=10),
            legend_title_text="País",
        )

        st.plotly_chart(
            figura_pie,
            use_container_width=True,
            config=configuracion_grafico,
        )
    else:
        st.info(
            "No existe la columna `pais_origen` en el conjunto de datos."
        )


# ---------------------------------------------------------
# Gráfico 3: Histograma de oyentes mensuales
# ---------------------------------------------------------
with columna_grafico_3:
    st.subheader("🎧 Distribución de oyentes mensuales")

    if "oyentes_mensuales_colombia" in df_filtrado.columns:
        datos_histograma = df_filtrado.dropna(
            subset=["oyentes_mensuales_colombia"]
        ).copy()

        datos_histograma["oyentes_millones"] = (
            datos_histograma["oyentes_mensuales_colombia"] / 1_000_000
        )

        figura_histograma = px.histogram(
            datos_histograma,
            x="oyentes_millones",
            nbins=15,
            marginal="box",
            color_discrete_sequence=["#00CC96"],
            template=template_grafico,
            labels={
                "oyentes_millones": "Oyentes mensuales en millones",
                "count": "Cantidad de artistas",
            },
            title="Concentración de audiencia mensual",
        )

        figura_histograma.update_traces(
            hovertemplate=(
                "Rango de oyentes: %{x}<br>"
                "Cantidad de artistas: %{y}<extra></extra>"
            )
        )

        figura_histograma.update_layout(
            height=500,
            margin=dict(l=10, r=10, t=70, b=10),
            bargap=0.08,
            xaxis_title="Oyentes mensuales en millones",
            yaxis_title="Cantidad de artistas",
        )

        st.plotly_chart(
            figura_histograma,
            use_container_width=True,
            config=configuracion_grafico,
        )
    else:
        st.info(
            "No existe la columna `oyentes_mensuales_colombia` "
            "en el conjunto de datos."
        )


# ---------------------------------------------------------
# Pie de página
# ---------------------------------------------------------
st.markdown("---")
st.caption(
    "🎸 Dashboard interactivo de artistas y audiencia musical | "
    "Construido con Python, Streamlit y Plotly Express"
)
