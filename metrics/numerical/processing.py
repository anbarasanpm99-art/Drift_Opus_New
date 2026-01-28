import numpy as np





def combined_grid(x, y):
    """
    Create sorted unique grid per column from two samples.
    """

    return np.sort(
        np.unique(
            np.concatenate([x, y], axis=0),
            axis=0
        ),
        axis=0
    )

def ecdf(data,grid):

    data=np.sort(data,axis=0)

    " broadcasting "
    data_br=data[:, None, :]
    grid_br=grid[None,:,:]

    return (data_br <= grid_br).sum(axis=0) / data.shape[0] 








def ks_sorted(data, grid):

    data_sorted = np.sort(data, axis=0)

    data_b = data_sorted[:, None, :]   # (n, 1, d)
    grid_b = grid[None, :, :]           # (1, k, d)

    return (data_b <= grid_b).sum(axis=0) / data_sorted.shape[0]
