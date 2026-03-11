import matplotlib.pyplot as plt
import streamlit as st


# GRAFICO DE PASTEL
def grafico_pie(df):

    estado_counts = df["STATUS"].value_counts()

    plt.figure()

    plt.pie(
        estado_counts,
        labels=estado_counts.index,
        autopct="%1.1f%%"
    )

    plt.title("Estado de los Pedidos")

    st.pyplot(plt.gcf())