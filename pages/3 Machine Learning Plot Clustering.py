import matplotlib.pyplot as plt
import streamlit as st

from vegetation_indices.clustering import fit_clusters, pixel_features

st.title("Machine Learning Plot Clustering")

if not all(index in st.session_state for index in ("ndvi", "gndvi", "dvi")):
    st.info("Primero calcula NDVI, GNDVI y DVI en la calculadora.")
    st.stop()

pixels = pixel_features(st.session_state.ndvi, st.session_state.gndvi, st.session_state.dvi)
if pixels.empty:
    st.warning("Las capas no contienen píxeles válidos para el agrupamiento.")
    st.stop()

st.subheader("Índices por píxel")
st.dataframe(pixels)

st.subheader("K-means")
if st.button("Evaluar N clusters"):
    candidates = range(1, min(9, len(pixels)) + 1)
    inertia = [fit_clusters(pixels, k, random_state=42).inertia_ for k in candidates]
    fig, ax = plt.subplots()
    ax.plot(candidates, inertia, marker="o")
    ax.set(title="Método del codo", xlabel="Número de clusters (K)", ylabel="Inercia")
    st.pyplot(fig)
    plt.close(fig)

n_clusters = st.number_input(
    "Número de clusters", min_value=1, max_value=len(pixels), value=min(4, len(pixels))
)
if st.button("Modelar y asignar clusters"):
    model = fit_clusters(pixels, n_clusters, random_state=182)
    st.session_state.df_km = pixels.assign(cluster=model.labels_)

if "df_km" not in st.session_state:
    st.stop()

results = st.session_state.df_km
st.dataframe(results)
if st.button("Graficar medias"):
    means = results.groupby("cluster")[["NDVI", "GNDVI", "DVI"]].mean()
    st.dataframe(means)
    axes = means.plot.bar(subplots=True, sharex=True, figsize=(8, 7))
    st.pyplot(axes[0].figure)
    plt.close(axes[0].figure)

if st.button("Graficar clusters"):
    rows, columns = st.session_state.ndvi.shape
    grid = results.pivot(index="x", columns="y", values="cluster")
    grid = grid.reindex(index=range(rows), columns=range(columns))
    fig, ax = plt.subplots()
    image = ax.imshow(
        grid,
        interpolation="nearest",
    )
    fig.colorbar(image, ax=ax, label="Cluster")
    ax.set(title="Clusters por píxel", xlabel="Columna", ylabel="Fila")
    st.pyplot(fig)
    plt.close(fig)
