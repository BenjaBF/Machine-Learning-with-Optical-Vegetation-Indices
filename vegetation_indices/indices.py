import numpy as np


def normalized_difference(nir, visible):
    nir = np.asarray(nir, dtype=float)
    visible = np.asarray(visible, dtype=float)
    denominator = nir + visible
    return np.divide(
        nir - visible,
        denominator,
        out=np.full_like(denominator, np.nan),
        where=denominator != 0,
    )


def difference(nir, red):
    return np.asarray(nir, dtype=float) - np.asarray(red, dtype=float)
