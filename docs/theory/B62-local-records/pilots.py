import csv
from pathlib import Path

def instrument():
    result=[]
    for link,hf in [('A',.23),('B',.38)]:
        for q in (0.,.5,1.):
            for species,forward,back in [('stored',.15,.15),('heat',hf,.46-hf)]:
                # The reciprocal-only observer receives no heat remote timestamp.
                remote=round((.127+1.16*(q+forward))*32768)/32768
                result.append([link,species,q,remote,round((q+forward+back)*32768)/32768])
    with open('pilots.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['link','species','source_send','receiver_stamp','source_return'])
        w.writerows(result)

if __name__=='__main__':instrument()
