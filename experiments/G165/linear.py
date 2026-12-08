"""Independent matrix solutions on the generated unit-link network."""
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import spsolve
from growth import START, END

def matrix(graph):
    index={name:i for i,name in enumerate(graph.vertices)}
    r=[]
    c=[]
    for _,u,v in graph.edges:
        r.extend((index[u],index[v]))
        c.extend((index[v],index[u]))
    A=coo_matrix((np.ones(len(r)),(r,c)),shape=(len(index),)*2).tocsr()
    deg=np.asarray(A.sum(axis=1)).ravel()
    return index,deg,(diags(deg)-A).tocsr()

def grounded(L, sink, rhs):
    keep=np.arange(len(rhs))!=sink
    x=np.zeros(len(rhs))
    x[keep]=spsolve(L[keep][:,keep],rhs[keep])
    return x

def conduct(graph,q):
    ids,deg,L=matrix(graph)
    rhs=np.zeros(len(ids))
    rhs[ids[START]]=q
    rhs[ids[END]]=-q
    x=grounded(L,ids[END],rhs)
    return x[ids[START]],float(max(abs(L@x-rhs)))

def passage(graph):
    ids,deg,L=matrix(graph)
    # The first-step equation is deg_i h_i − sum_j A_ij h_j = deg_i off the trap.
    return (grounded(L,ids[END],deg)[ids[START]],grounded(L,ids[START],deg)[ids[END]])
