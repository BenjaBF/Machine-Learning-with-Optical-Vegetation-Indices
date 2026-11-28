import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

from vegetation_indices.indices import difference, normalized_difference

st.title("Calculadora de índices vegetativos")

if not all(band in st.session_state for band in ("red", "green", "nir")):
    st.info("Primero carga las capas roja, verde e infrarroja en la página principal.")
    st.stop()

red = st.session_state.red
green = st.session_state.green
nir = st.session_state.nir
if red.shape != green.shape or red.shape != nir.shape:
    st.error("Las tres capas deben estar alineadas y tener las mismas dimensiones.")
    st.stop()

for name, calculation, visible, palette in (
    ("NDVI", normalized_difference, red, "RdYlGn"),
    ("DVI", difference, red, "RdYlGn"),
    ("GNDVI", normalized_difference, green, "Greens"),
):
    if st.button(f"Calcular {name}"):
        st.session_state[name.lower()] = pd.DataFrame(calculation(nir, visible))
        st.session_state.pop("df_km", None)

    if name.lower() in st.session_state:
        with st.expander(name):
            values = st.session_state[name.lower()]
            st.dataframe(values)
            fig, ax = plt.subplots()
            sns.heatmap(values, cmap=palette, vmin=0, vmax=1, ax=ax)
            st.pyplot(fig)
            plt.close(fig)
