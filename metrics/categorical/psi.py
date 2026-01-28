import pandas as pd
import numpy as np
from utils import categorical_
from metrics.categorical.processing import Bins_,Combine_Cat
import warnings


def PSI(x,y,columns):
   
    x_zip = Bins_(x)
    y_zip = Bins_(y)

    x_dist=Combine_Cat(x_zip,y_zip,len(x))
    y_dist=Combine_Cat(y_zip,x_zip,len(y))

    psi = np.sum((x_dist - y_dist) * np.log(x_dist/y_dist))

    return psi


if __name__ == '__main__':
    source=pd.read_csv(r"C:\\Users\\Anbarasan\\OneDrive\\Desktop\\DriftOpus\\data\\source.csv")
    stream=pd.read_csv(r"C:\\Users\\Anbarasan\\OneDrive\\Desktop\\DriftOpus\\data\\stream.csv")
    target_column="Outlet_Type"
    source,stream,columns = categorical_(source[["Item_Type","Outlet_Location_Type","Outlet_Type"]], stream[["Item_Type","Outlet_Location_Type","Outlet_Type"]], target_column)
    print(PSI(source, stream, columns))
 
