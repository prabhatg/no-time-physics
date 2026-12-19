from induce import *
def run():
    for n in (30,50,80):
        A=draw(n,False)
        save('test%d.dat'%n,A)
        print('sampled',n,flush=True)
if __name__=='__main__':run()
