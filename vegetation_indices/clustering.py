import numpy as np
import pandas as pd
from sklearn.cluster import KMeans


def pixel_features(ndvi, gndvi, dvi):
    rows, columns = np.indices(ndvi.shape)
    pixels = pd.DataFrame({
        "x": rows.ravel(order="F"),
        "y": columns.ravel(order="F"),
        "NDVI": np.asarray(ndvi).ravel(order="F"),
        "GNDVI": np.asarray(gndvi).ravel(order="F"),
        "DVI": np.asarray(dvi).ravel(order="F"),
    })
    valid = np.isfinite(pixels.to_numpy()).all(axis=1)
    return pixels.loc[valid].reset_index(drop=True)


def fit_clusters(pixels, n_clusters, random_state):
    # Keep pixel coordinates among the features, as in the original analysis.
    model = KMeans(n_clusters=n_clusters, n_init="auto", random_state=random_state)
    return model.fit(pixels[["x", "y", "NDVI", "GNDVI", "DVI"]].to_numpy())
