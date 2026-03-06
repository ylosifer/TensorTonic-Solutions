import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    # Write code here
    x=np.asarray(x,dtype=float)
    e=np.exp(-x)
    d=1+e
    res=1/d
    return res
    pass