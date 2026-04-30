import numpy as np

def global_avg_pool(x):
    """
    Compute global average pooling over spatial dims.
    Supports (C,H,W) => (C,) and (N,C,H,W) => (N,C).
    """
    # Write code here
    # data = np.array([
    #     [
    #         [2,3],
    #         [4,5],
    #     ],
    #     [
    #         [1,2],
    #         [3,4],
    #     ]
    # ])
    if x.ndim == 3:
        return np.average(x, axis=(1,2))
    else:
        return np.average(x,axis=(2,3))
