import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="IA Optimización Caseros", layout="centered")

st.title("🚀 Asistente de IA - Optimización Caseros")
st.write("Predicción de compra de insumos inteligente.")

ventas_actuales = st.number_input("Ventas del mes actual (unidades)", value=100)
tendencia = st.slider("Tendencia del mercado (%)", -50, 50, 10)

prediccion = ventas_actuales * (1 + tendencia/100) * 1.1

st.divider()
st.metric(label="STOCK SUGERIDO PARA EL PRÓXIMO MES", value=f"{int(prediccion)} unidades")

if st.button("Ver análisis de proyección diaria"):
    data = pd.DataFrame(np.random.randn(10, 1) + [prediccion/10], columns=['Demanda Estimada'])
    st.line_chart(data)
    st.success("Análisis completado para la gerencia.")
