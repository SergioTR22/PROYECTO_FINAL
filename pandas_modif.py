import pandas as pd
import numpy as np
import streamlit as st

# CARGAR BBDD
def limpieza():
    df_origen = pd.read_csv('Dataset_Distribucion.csv', sep=";")
    
    #Renombrando columnas
    df_origen.rename(columns={
        'DOCUMENTO': 'ID PEDIDO',
        'DNI_CLIENTE': 'DNI CLIENTE',
        'CLIENTE': 'NOMBRE Y APELLIDO',
        'FECHA_PEDIDO': 'FECHA DE PEDIDO',
        'FECHA_FACTURACION': 'FECHA DE FACTURACIÓN',
        'FECHA_DESPACHO': 'FECHA DE DESPACHO',
        'FECHA_RECEPCION': 'FECHA DE RECEPCIÓN',
        'DISTRIBUIDOR': 'EMPRESA DISTRIBUIDORA',
        'TOTAL': 'IMPORTE DEL PEDIDO'
    }, inplace=True)
    
    # Establecer el índice solicitado
    df_origen.set_index('ID PEDIDO', inplace=True)
    
    # Editar el dtype  de las columnas

    df_origen["DNI CLIENTE"] = df_origen["DNI CLIENTE"].astype("string")
    
    df_origen["FECHA DE PEDIDO"] = pd.to_datetime(df_origen["FECHA DE PEDIDO"],format="%d/%m/%Y %H:%M",errors="coerce")
    df_origen["FECHA DE FACTURACIÓN"] = pd.to_datetime(df_origen["FECHA DE FACTURACIÓN"],format="%d/%m/%Y %H:%M",errors="coerce")
    df_origen["FECHA DE DESPACHO"] = pd.to_datetime(df_origen["FECHA DE DESPACHO"],format="%d/%m/%Y %H:%M",errors="coerce")
    df_origen["FECHA DE RECEPCIÓN"] = pd.to_datetime(df_origen["FECHA DE RECEPCIÓN"],format="%d/%m/%Y %H:%M",errors="coerce")
    df_origen["FECHA DE PEDIDO"] = pd.to_datetime(df_origen["FECHA DE PEDIDO"],format="%d/%m/%Y %H:%M",errors="coerce")
    df_origen["FECHA LIMITE ENTREGA"] = pd.to_datetime(df_origen["FECHA LIMITE ENTREGA"],format="%d/%m/%Y %H:%M",errors="coerce")
    
    # Extrae el nombre del mes de la fecha de pedido
    df_origen["MES"] = df_origen["FECHA DE PEDIDO"].dt.month_name()
    
    # Extrae el numero del mes de la fecha de pedido
    df_origen["MES_NUM"] = df_origen["FECHA DE PEDIDO"].dt.month
    
    # Identificando si el pedido fue entregado a tiempo, tarde o no fue entregado.
    df_origen["STATUS"] = np.where(df_origen["FECHA DE RECEPCIÓN"].isna(),"No entregado",
        np.where(df_origen["FECHA DE RECEPCIÓN"] <= df_origen["FECHA LIMITE ENTREGA"],"Entrega a Tiempo","Entrega Tarde")
        )
    
    return df_origen

def tabla_distribuidores(df):

    # agrupar por empresa y estado
    tabla = df.pivot_table(
        index="EMPRESA DISTRIBUIDORA",
        columns="STATUS",
        aggfunc="size",
        fill_value=0
    )

    # calcular OTD
    tabla["OTD %"] = (
        tabla["Entrega a Tiempo"] /
        (tabla["Entrega a Tiempo"] + tabla["Entrega Tarde"] + tabla["No entregado"])
    ) * 100

    tabla["OTD %"] = tabla["OTD %"].round(1)

    # ordenar por OTD
    tabla = tabla.sort_values("OTD %", ascending=False)

    st.dataframe(tabla)