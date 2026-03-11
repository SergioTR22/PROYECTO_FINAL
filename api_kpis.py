import streamlit as st


def kpi(title, icon, value):
    st.markdown(
        f"""
    <div class="kpi-card">
        <div class="kpi-title">{icon} {title}</div>
        <div class="kpi-value">{value}</div>
    </div>
    """,
        unsafe_allow_html=True,
    )


# ---- KPI LAYOUT FUNCTION ----
def plot_kpis1(df):
    total_pedidos = len(df)
    pedidos_entregados = df["FECHA DE RECEPCIÓN"].count()
    pedido_a_tiempo = (df["STATUS"] == "Entrega a Tiempo").sum()
    
    OTD = (pedido_a_tiempo / total_pedidos)*100

    c1, c2, c3  = st.columns(3)

    with c1:
        kpi("Total Pedidos", "📦", f"{total_pedidos:,}")
        
    with c2:
        kpi("Pedidos entregados", "✅", f"{pedidos_entregados:,}")
        
    with c3:
        kpi("OTD", "🚚", f"{OTD:.2f}%")
        

def plot_kpis2(df):
    total_clientes = df["DNI CLIENTE"].nunique()
    total_importe = df["IMPORTE DEL PEDIDO"].sum()

    c1, c2  = st.columns(2)

    with c1:
        kpi("Total Clientes", "👥", f"{total_clientes:,}")

    with c2:
        kpi("Total Importe", "💵", f"S/ {total_importe:,.2f}")
        
