"""Reduce the public 32 s v3 records. Pass a cache directory or download from GWOSC."""
import sys,hashlib,pathlib,urllib.request
import numpy as np,h5py
from scipy.signal import windows,welch
base="https://gwosc.org/eventapi/json/GWTC-1-confident/GW150914/v3/"
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'cache')
root.mkdir(exist_ok=True)
checks=['c5ea87beced5094b56b4d694f3a36e6d59f74d3a46e546b980a6a199d1f252a9',
        '9d65bde82f7ec035bea4c02228bce4acb3dcaae774c047edce71ef2ad64f1cc4']
fs=4096
def bins(a):
    b=a-a.mean()
    return np.fft.rfft(b*windows.tukey(len(b),.125))[:1401]/fs
data=[];psd=[];other=[]
for det,digest in zip('HL',checks):
    path=root/(det+'-'+det+'1_GWOSC_4KHZ_R1-1126259447-32.hdf5')
    if not path.exists():urllib.request.urlretrieve(base+path.name,path)
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
    with h5py.File(path) as h:
        strain=h['strain/Strain'][:]
        assert h['meta/GPSstart'][()]==1126259447 and len(strain)==32*fs
        assert np.isfinite(strain).all()
        dq=h['quality/simple/DQmask'][:]
        print(det,path.name,digest,'DQ',np.unique(dq))
        assert np.all(dq&1)
    # Off-source starts 0..8 and 16..24 with no segment straddling the event.
    off=np.stack([strain[i*fs:(i+4)*fs] for i in [*range(9),*range(16,25)]])
    p=welch(off,fs=fs,window='hann',nperseg=4*fs,noverlap=0)[1][:,:1401]
    n=len(off)
    correction=1+sum(1/(2*j+1)-1/(2*j) for j in range(1,(n-1)//2+1))
    psd.append(np.median(p,axis=0)/correction)
    data.append(bins(strain[13*fs:17*fs]))
    other.append([bins(strain[i*fs:(i+4)*fs]) for i in (1,5,9,17,21,25)])
np.savez_compressed('strain.npz',psd=psd,event=data,off=np.array(other).transpose(1,0,2))
