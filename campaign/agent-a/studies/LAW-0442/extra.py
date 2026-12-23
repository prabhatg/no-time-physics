"""Follow-up black hole binary and glitch-cleaned binary neutron star."""
import sys,hashlib,pathlib,urllib.request
from search import scan
import numpy as np,h5py
from scipy.signal import welch,windows
folder=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'cache')
folder.mkdir(exist_ok=True)
fs=4096
sources=[
('170814','GWTC-1-confident/GW170814/v3/','GWOSC_4KHZ_R1-1186741846-32.hdf5',
 ['3989e7996a78176d884ca730c972ad56d9608b33577b017ec4c418ffb11a6b55','73d689127cc299922c1e5be6737a278a5899a90130cfa1f5983b6918f43ee839']),
('170817','O1_O2-Preliminary/GW170817/v2/','LOSC_CLN_4_V1-1187007040-2048.hdf5',
 ['27c47e0620a4668d63d13b49e3a9291a9f73ba4ea56e745999d997f6ea0b2ff6','f6bad02d25ffd645048d56e34f941b0a219a34afac2170f658151c5b7e71fea2'])]
def read(which):
    ev,base,suf,checks=sources[which]
    data=[];psd=[]
    for det,chk in zip('HL',checks):
        file=folder/(det+'-'+det+'1_'+suf)
        if not file.exists():urllib.request.urlretrieve('https://gwosc.org/eventapi/json/'+base+file.name,file)
        assert hashlib.sha256(file.read_bytes()).hexdigest()==chk
        with h5py.File(file) as h:
            y=h['strain/Strain'][:]
            dq=h['quality/simple/DQmask'][:]
            assert h['meta/GPSstart'][()]==[1186741846,1187007040][which]
        assert np.isfinite(y).all()
        offset,T,bins=(1828,16,16001) if which else (13,4,1401)
        assert np.all(dq[offset:offset+T]&1)
        print(ev,det,chk,'DQ on',np.unique(dq[offset:offset+T]))
        x=y[fs*offset:fs*(offset+T)]
        data.append(np.fft.rfft((x-x.mean())*windows.tukey(len(x),.125))[:bins]/fs)
        starts=range(0,1536-15,8) if which else [*range(9),*range(16,25)]
        segments=np.stack([y[i*fs:(i+T)*fs] for i in starts if np.all(dq[i:i+T]&1)])
        n=len(segments)
        print('PSD segment count',n)
        p=welch(segments,fs=fs,window='hann',nperseg=T*fs,noverlap=0)[1][:,:bins]
        psd.append(np.median(p,axis=0)/(1+sum(1/(2*j+1)-1/(2*j) for j in range(1,(n-1)//2+1))))
    return np.array(data),np.array(psd)
if __name__=='__main__':
    for i in [0,1]:
        ev=sources[i][0]
        if '--offline' in sys.argv:
            saved=np.load(ev+'.npz')
            d,p=saved['event'],saved['psd']
        else:
            d,p=read(i)
            np.savez_compressed(ev+'.npz',event=d,psd=p)
        scan(d,ev,low=60 if i else 30,high=1000 if i else 350,psd=p,event=ev)
        if i:scan(d,'500Hz',low=60,high=500,psd=p,event=ev)
