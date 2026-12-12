from itertools import product
from math import cos,sin
fixtures=list(product(range(2),[1,-1],[0.,.81],[1,12]))
q=[2,3,1]
mass=[8,13,5]
hopping=[.57,1.37,.88]
capture=[.86,1.46,1.12]
loss=[.087,.063,.074]
launch=[.16,1.47,.54]
angle=.61
pilot=[cos(angle),sin(angle)]
# U=(1,0), L=(cosine, orientation*sine)
geometry=[(.6,.8,1.,.84,.93,1.17),(-.8,.6,.77,1.24,1.13,.71)]
def pilots(scale):
    return [x/launch[2] for x in launch],scale*launch[2]/(scale*launch[2]+loss[2])
