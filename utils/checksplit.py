import pandas as pd
import numpy as np

def order_check(source:pd.DataFrame, stream:pd.DataFrame, target:str):
    source = source.drop(columns = target)
    stream = stream.drop(columns = target)
    order_cols = source.columns
    stream = stream[order_cols]
    return source, stream


def  num_split(source:pd.DataFrame, stream:pd.DataFrame):

    source_num_data=source.select_dtypes(include=['int','float'])

    stream_num_data=stream.select_dtypes(include=['int','float'])


    return np.array(source_num_data),np.array(stream_num_data), source_num_data.columns

def  cat_split(source:pd.DataFrame, stream:pd.DataFrame):

    source_cat_data=source.select_dtypes(include=['object','bool'])

    stream_cat_data=stream.select_dtypes(include=['object','bool'])

    return np.array(source_cat_data),np.array(stream_cat_data), source_cat_data.columns



def numerical_(source:pd.DataFrame, stream:pd.DataFrame, target:str):

    source,stream=order_check(source, stream, target)

    source_num_data,stream_num_data,columns=num_split(source, stream)

    return source_num_data,stream_num_data, columns


def categorical_(source:pd.DataFrame, stream:pd.DataFrame, target:str):

    source,stream=order_check(source, stream, target)

    source_cat_data,stream_cat_data,columns=cat_split(source, stream)

    return source_cat_data,stream_cat_data, columns




