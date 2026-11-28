from pathlib import Path

import matplotlib.pyplot as plt
import rasterio
import streamlit as st
from rasterio.io import MemoryFile
from rasterio.plot import show

SAMPLE_DIR = Path(__file__).resolve().parent / "data" / "sample"
BANDS = {
    "red": ("Capa Roja / Red", "red.TIF"),
    "green": ("Capa Verde / Green", "gre.TIF"),
    "nir": ("Infrarrojo Cercano / Near Infrared", "nir.TIF"),
}


@st.cache_data
def read_band(content):
    with MemoryFile(content) as memory, memory.open() as dataset:
        values = dataset.read(1, masked=True).astype(float).filled(float("nan"))
        return values, dataset.transform, dataset.count


st.markdown("# Clasificador de terrenos según índices vegetativos")
st.sidebar.markdown("# Cargar capas / Load layers")
previous_mode = st.session_state.get("loaded_input_mode", "Carga manual")
options = ("Carga manual", "Imágenes de ejemplo")
mode = st.radio(
    "Fuente de imágenes / Image source",
    options,
    index=options.index(previous_mode),
    horizontal=True,
    key="input_mode",
)

previous_sources = st.session_state.get("band_sources", {})
if mode == "Imágenes de ejemplo":
    sources = {key: (SAMPLE_DIR / filename).read_bytes() for key, (_, filename) in BANDS.items()}
    sources["rgb"] = (SAMPLE_DIR / "rgb.JPG").read_bytes()
else:
    sources = previous_sources if previous_mode == mode else {}
    with st.form("manual_layers"):
        uploads = {
            key: st.file_uploader(title, type=["tif", "tiff"], key=f"upload_{key}")
            for key, (title, _) in BANDS.items()
        }
        uploads["rgb"] = st.file_uploader("Imagen RGB (opcional)", type=["jpg", "jpeg"])
        if st.form_submit_button("Cargar capas"):
            sources = {key: upload.getvalue() for key, upload in uploads.items() if upload is not None}

if "rgb" in sources:
    st.image(sources["rgb"], caption="Imagen RGB")

for key, (title, _) in BANDS.items():
    content = sources.get(key)
    if content is None:
        st.session_state.pop(key, None)
        continue

    try:
        values, transform, count = read_band(content)
    except rasterio.errors.RasterioError:
        st.session_state.pop(key, None)
        st.error(f"No se pudo leer {title}. Selecciona un TIFF válido.")
        continue

    st.session_state[key] = values
    fig, ax = plt.subplots()
    show(values, transform=transform, ax=ax, title=title)
    st.pyplot(fig)
    plt.close(fig)
    st.caption(f"Bandas: {count} · Ancho: {values.shape[1]} · Alto: {values.shape[0]}")

if mode != previous_mode or sources != previous_sources:
    for key in ("ndvi", "gndvi", "dvi", "df_km"):
        st.session_state.pop(key, None)
st.session_state.band_sources = sources
st.session_state.loaded_input_mode = mode
