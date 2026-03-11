import streamlit as st
from pandas_modif import limpieza, tabla_distribuidores
from api_kpis import plot_kpis1, plot_kpis2
from api_altair import grafico_pedidos_mes, grafico_pedidos_mes_estado
from seaborn_grafico import pedidos_provincia_top10
from random_grafico import grafico_pie
from plotly_grafico import grafico_plotly_importe_mes, mapa_pedidos

st.set_page_config(layout="wide", page_title="Distribución de Pedidos", page_icon="🚚")

st.title("🚚 DISTRIBUCIÓN DE PEDIDOS 2024")
st.divider()

df_origen = limpieza()
# --- SIDEBAR: FILTROS ---
#st.sidebar.title("🔍 Filtros")

with st.sidebar:
    st.header("🔍 Filtros")

    mes = st.multiselect(
        "Mes",
        df_origen["MES"].unique()
    )
        
    empresa = st.multiselect(
        "Empresa",
        df_origen["EMPRESA DISTRIBUIDORA"].unique()
    )

    estado = st.multiselect(
        "Estado",
        df_origen["STATUS"].unique()
    )

# ---------------- DATAFRAME CON TODOS LOS FILTROS ----------------
df_filtrado_total = df_origen.copy()

if mes:
    df_filtrado_total = df_filtrado_total[
        df_filtrado_total["MES"].isin(mes)
    ]

if empresa:
    df_filtrado_total = df_filtrado_total[
        df_filtrado_total["EMPRESA DISTRIBUIDORA"].isin(empresa)
    ]

if estado:
    df_filtrado_total = df_filtrado_total[
        df_filtrado_total["STATUS"].isin(estado)
    ]


# ---------------- DATAFRAME SIN FILTRO DE ESTADO ----------------
df_sin_estado = df_origen.copy()

if mes:
    df_sin_estado = df_sin_estado[
        df_sin_estado["FECHA DE PEDIDO"].dt.month_name().isin(mes)
    ]

if empresa:
    df_sin_estado = df_sin_estado[
        df_sin_estado["EMPRESA DISTRIBUIDORA"].isin(empresa)
    ]
    
# ---------------- DATAFRAME SIN FILTRO DE MES ----------------
df_sin_mes = df_origen.copy()

if empresa:
    df_sin_mes = df_sin_mes[
        df_sin_mes["EMPRESA DISTRIBUIDORA"].isin(empresa)
    ]
    
if estado:
    df_sin_mes = df_sin_mes[
        df_sin_mes["STATUS"].isin(estado)
    ]    
    
df_filtro_empresa = df_origen.copy()

if empresa:
    df_filtro_empresa = df_filtro_empresa[
        df_filtro_empresa["EMPRESA DISTRIBUIDORA"].isin(empresa)
    ]

    
    
# 1. Define the tabs
tab_p, tab_c = st.tabs(["📦 PEDIDOS", "📊 ANALISIS EXTRA"])

# --- TAB 1: API PEDIDOS ---
with tab_p:
    
    plot_kpis1(df_sin_estado)
    st.divider()
        
    top_left, top_right = st.columns((2, 3))
    with top_left:
        grafico_pedidos_mes(df_sin_mes)
        
    with top_right:

        grafico_pedidos_mes_estado(df_filtro_empresa)
        
    st.divider()
    
    mid_left, mid_right = st.columns((2, 1))
    with mid_left:
        pedidos_provincia_top10(df_filtrado_total)
        
    with mid_right:
        grafico_pie(df_sin_estado)
    
    st.divider()
    
    
with tab_c:
    
    plot_kpis2(df_filtrado_total)
    st.divider()

    top_left, top_right = st.columns((2, 1))
    with top_left:
        grafico_plotly_importe_mes(df_sin_mes)
        
    with top_right:   
        mapa_pedidos(df_filtrado_total)
    
    
    st.divider()

tabla_distribuidores(df_sin_estado)
 