import plotly.express as px
import pandas as pd
import streamlit as st

#GRAFICO DE BARRAS 
def grafico_plotly_importe_mes(df):

    df_group = df.groupby(["MES_NUM","MES"])["IMPORTE DEL PEDIDO"].sum().reset_index()

    df_group = df_group.sort_values("MES_NUM")

    fig = px.bar(
        df_group,
        x="MES",
        y="IMPORTE DEL PEDIDO",
        text="IMPORTE DEL PEDIDO",
        color_discrete_sequence=["#2EC184"],
        title="Importe Total por Mes"
    )

    fig.update_traces(
        texttemplate="S/ %{text:,.0f}",
        textposition="outside",
        textfont=dict(size=14, color="black")
    )

    st.plotly_chart(fig, use_container_width=True)


# GRAFICO DE MAPA
def mapa_pedidos(df):

    fig = px.scatter_mapbox(
        df,
        lat="LATITUD",
        lon="LONGITUD",
        color="STATUS",
        hover_data=["DNI CLIENTE", "IMPORTE DEL PEDIDO"],
        zoom=3,
        height=500
    )

    fig.update_layout(
        mapbox_style="open-street-map",
        title="Destino de Pedidos"
    )

    st.plotly_chart(fig, use_container_width=True)