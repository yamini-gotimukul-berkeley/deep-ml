import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    # Your code here
    return((np.arange(0, a.size, dtype=float)*0.0 +1.0) @ a)

