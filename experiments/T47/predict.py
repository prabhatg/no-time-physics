"""Compose real SU(2) quaternions in traversal order. Reference is the identity route."""
from common import read,load,write
import numpy as np,sys,math
def product(x,y):
    a,u=x;b,v=y
    return a*b-np.dot(u,v),a*v+b*u+np.cross(u,v)
def run(out):
    h=next(r for r in read('T28_calibration.csv') if r['material']=='H')
    angle=math.atan2(float(h['sin']),float(h['cos']))
    rows=[]
    for mirror in load()['fixtures']:
        for word in load()['words']:
            q=(1.,np.zeros(3)); scalar=0.
            for symbol in word:
                axis='ABC'.index(symbol.upper()); sign=1 if symbol.isupper() else -1
                vector=np.eye(3)[axis]*math.sin(angle)*sign*(mirror if axis==2 else 1)
                q=product((math.cos(angle),vector),q); scalar+=angle*sign
            for gauge in load()['gauges']:
                rows.append(dict(mirror=str(mirror),word=word or 'empty',gauge=gauge,trace_half=q[0],bright=(1+q[0])/2,dark=(1-q[0])/2,commuting_bright=(1+math.cos(scalar))/2))
    write(out,'forecast.csv',rows)
if __name__=='__main__':run(sys.argv[1])
