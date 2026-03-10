import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

st.title("Sistema de Control de Asistencia")

# cargar datos
df = pd.read_csv("df_diario.csv", parse_dates=["jornada_laboral"])

# filtro usuario
usuario = st.sidebar.selectbox(
    "Seleccionar usuario",
    sorted(df["id_usuario"].unique())
)

df_user = df[df["id_usuario"] == usuario]

st.subheader("Datos del usuario")

st.dataframe(df_user)

st.subheader("Horas efectivas por día")

st.line_chart(
    df_user.set_index("jornada_laboral")["horas_efectivas"]
)

st.subheader("Porcentaje de jornada")

st.bar_chart(
    df_user.set_index("jornada_laboral")["porcentaje_jornada"]
)