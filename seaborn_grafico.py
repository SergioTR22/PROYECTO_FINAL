import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

def pedidos_provincia_top10(df):

    top10 = df["PROVINCIA"].value_counts().head(10)

    plt.figure(figsize=(11,5))

    sns.barplot(
        x=top10.values,
        y=top10.index,
        palette="viridis"
    )
    for i, v in enumerate(top10.values):
        plt.text(v + 5, i, str(v), va='center')
        
    plt.title("Top 10 Provincias con más Pedidos")
    plt.xlabel("")
    plt.ylabel("")

    st.pyplot(plt.gcf())