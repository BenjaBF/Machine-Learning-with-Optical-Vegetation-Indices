# Machine Learning with Optical Vegetation Indices

A Streamlit app and a companion notebook for exploring how vegetation varies within an agricultural field. The workflow computes NDVI, GNDVI, and DVI from multispectral TIFF bands, then uses K-means to group pixels and display the resulting zones.

[Open the Streamlit demo](https://mlopticalvegindices.streamlit.app/)

## Run locally

Create and activate a virtual environment, then run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python -m streamlit run Vegetation_Indices_Plot_Classifier.py
```

1. On the home page, select **Imágenes de ejemplo** or upload aligned red, green, and near-infrared TIFFs with **Carga manual**. The RGB image is optional and serves as a visual reference.
2. In **Vegetation Indices Calculator**, calculate NDVI, DVI, and GNDVI.
3. In **Machine Learning Plot Clustering**, use the elbow plot to explore values of K, fit a model, and view the cluster map and mean index values.

To run the notebook, install JupyterLab in the same environment with `python -m pip install jupyterlab`. Launch it from the repository root with `python -m jupyterlab` and run [the notebook](notebooks/vegetation_indices.ipynb) from top to bottom.

## Repository layout

| Path | Contents |
| --- | --- |
| `Vegetation_Indices_Plot_Classifier.py` | Streamlit entry point and image loading |
| `pages/` | Streamlit pages for index calculation and clustering |
| `vegetation_indices/` | Index and clustering functions shared by the app and notebook |
| `notebooks/` | Exploratory walkthrough with the sample images |
| `data/sample/` | Bundled red, green, and near-infrared TIFFs, an RGB reference, and an optional red-edge TIFF |
| `requirements.txt` | Python dependencies for the app and analysis |

## Method and limitations

NDVI is `(NIR - red) / (NIR + red)`, GNDVI is `(NIR - green) / (NIR + green)`, and DVI is `NIR - red`. Pixels with missing bands or undefined indices are excluded from clustering. Use bands from the same grid with matching extents, resolution, and orientation.

K-means uses the three indices and the row and column coordinates on their original scales, so those scales influence the resulting zones. The elbow plot summarizes within-cluster variation. The zones are exploratory and would require field validation before use in agronomic decisions.
