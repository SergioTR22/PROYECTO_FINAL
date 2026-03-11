import altair as alt
import streamlit as st
import pandas as pd

# GRAFICO DE LINEAS
def grafico_pedidos_mes(df):

    df["FECHA DE PEDIDO"] = pd.to_datetime(df["FECHA DE PEDIDO"])

    base = alt.Chart(df).encode(
        x=alt.X("month(FECHA DE PEDIDO):T", title="Mes"),
        y=alt.Y("count()", title="Cantidad de Pedidos")
    )

    linea = base.mark_line(point=True)

    texto = base.mark_text(
        dy=-10,  # posición del texto sobre el punto
        size=12
    ).encode(
        text="count()"
    )

    chart = linea + texto

    chart = chart.properties(
        title="Pedidos por Mes"
    )

    st.altair_chart(chart, use_container_width=True)

# GRAFICO DE BARRAS APILADAS

def grafico_pedidos_mes_estado(df):

    # ----- ORDEN DEL STACK -----
    orden = {
        "No entregado": 1,
        "Entrega a Tiempo": 2,
        "Entrega Tarde": 3
    }

    df["orden_status"] = df["STATUS"].map(orden)

    # ----- BARRAS -----
    barras = alt.Chart(df).mark_bar().encode(
        x=alt.X("MES:N",
                title="Mes",
                sort=alt.SortField(field="MES_NUM", order="ascending")
                ),
        y=alt.Y("count()",title="Cantidad de Pedidos"),
        color=alt.Color(
            "STATUS:N",
            scale=alt.Scale(
                domain=["Entrega a Tiempo","Entrega Tarde","No entregado"],
                range=["#149434","#6F94A0","#DD1616"]
            ),
            title="Estado"
        ),
        order=alt.Order("orden_status:Q")
    )

    # ----- TEXTO -----
    texto = alt.Chart(df).mark_text(
        baseline="line-top",
        color="Black",
        size=12
    ).encode(
        x=alt.X("MES:N", sort=alt.SortField(field="MES_NUM", order="ascending")),
        y=alt.Y("count()", stack=True),
        text="count()",
        detail="STATUS:N",
        order=alt.Order("orden_status:Q")
    )

    chart = barras + texto

    chart = chart.properties(
        title="Pedidos por Mes (Estado)"
    )

    st.altair_chart(chart, use_container_width=True)