"""The classifier has only the responses, standard line type and the locked model."""
from circuit import *
def classify(y):
    answers=''
    for l,batch in zip([100,200],y.reshape(2,64,N)):
        t=templates(line(l))
        r=[projection(row,t) for row in batch]
        answers+=''.join('1' if x>0 else '0' if x<0 else '?' for x in r)+'\n'
    return answers
if __name__=='__main__':
    with open('choices.txt','x') as f:f.write(classify(np.load('masked.npy')))
