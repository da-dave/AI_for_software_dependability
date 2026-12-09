import numpy as np

def space_to_depth(x: np.ndarray, block: int) -> np.ndarray:
    n, c, h, w = x.shape
    
    # Reshape to (n, c, h // block, block, w // block, block)
    x_reshaped = x.reshape(n, c, h // block, block, w // block, block)
    
    # Transpose to (n, c, w // block, block, h // block, block) -> (0, 3, 5, 1, 2, 4)
    # Original indices: (0=n, 1=c, 2=h//block, 3=block, 4=w//block, 5=block)
    # Target indices: (0=n, 3=block, 4=w//block, 1=c, 2=h//block, 5=block)
    # The requested target shape (0, 3, 5, 1, 2, 4) seems to map to:
    # 0 -> n
    # 3 -> block (from h)
    # 5 -> block (from w)
    # 1 -> c
    # 2 -> h//block
    # 4 -> w//block
    x_transposed = x_reshaped.transpose(0, 3, 5, 1, 2, 4)
    
    # Reshape to (n, c * (block**2), h // block, w // block)
    output_shape = (n, c * (block**2), h // block, w // block)
    y = x_transposed.reshape(output_shape)
    
    return y
