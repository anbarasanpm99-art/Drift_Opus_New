import numpy as np
import pandas as pd
from utils import numerical_
from metrics.numerical.preprocessing import combined_grid,ecdf



def ks_test(x,y,columns):
    # Sort each column

    grid=combined_grid(x,y)

    Fx=ecdf(x,grid)
    Fy=ecdf(y,grid)


    D = np.max(np.abs(Fx - Fy), axis=0)  # (d,)

  
    return dict(zip(columns, D))


if __name__ == '__main__':
    source=pd.read_csv(r"C:\\Users\\Anbarasan\\OneDrive\\Desktop\\DriftOpus\\data\\source.csv")
    stream=pd.read_csv(r"C:\\Users\\Anbarasan\\OneDrive\\Desktop\\DriftOpus\\data\\stream.csv")
    target_column="Outlet_Type"
    source,stream,columns = numerical_(source, stream, target_column)
    print(ks_test(source, stream, columns))
 