import numpy as np

def Bins_(data):

    data_unique,cnt = np.unique(data, return_counts=True)

    data_zip = dict(zip(data_unique, np.float16(cnt)))

    return data_zip


def Combine_Cat(x,y,length):

    f=x | y

    combine={k:x.get(k,np.float16(1e-01)) for k in f.keys()}
    dist = np.array([x for x in combine.values()])/length

    return dist