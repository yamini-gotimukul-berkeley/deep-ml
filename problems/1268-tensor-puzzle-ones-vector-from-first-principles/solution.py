import numpy as np

def ones(n: int) -> np.ndarray:
    """Return a length-n float vector of ones without calling np.ones."""
    # Your code here ]

    #return np.array([1 for i in range(n)], dtype=np.float32)
    return np.arange(n)*0.0 + 1.0