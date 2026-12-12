import numpy as np, json
from apparatus import rows
def density(data):
    return np.array(data['real'])+1j*np.array(data['imag'])
def outputs(rho,flags,J):
    r=rho.reshape(2,3,2,3)
    a=2*np.trace(r,axis1=1,axis2=3)[1,0]
    b=3*np.trace(r,axis1=0,axis2=2)[1,0]
    return np.r_[flags,J,a.real,a.imag,b.real,b.imag,rho.sum().real/6]
def negative(rho):
    v=np.linalg.eigvalsh(rho.reshape(2,3,2,3).transpose(2,1,0,3).reshape(6,6))
    return -v[v<0].sum()/np.trace(rho).real
def package(rho,flags,J):
    return {k:np.asarray(v).round(12).tolist() for k,v in dict(real=rho.real,imag=rho.imag,flags=flags,J=J,output=outputs(rho,flags,J),neg=negative(rho)).items()}
if __name__=='__main__':
    data={}; spectra={}
    for i,row in enumerate(rows):
        for t in ([360,320,400] if i==1 else [360]):
            r=np.load('sp_%d_320_%d.npz'%(i,t))
            name=row[0] if t==360 else 'N%d'%t
            data[name]=package(r['rho'],r['flags'],r['J'])
            spectra[name]=np.fft.fftshift(r['power']).reshape(40,8,40,8).sum((1,3)).round(12)
            print(name,'total',round(sum(r['flags']),7),'ports',np.round(data[name]['output'],5),'neg',data[name]['neg'])
    json.dump(data,open('locked.json','w'))
    np.savez_compressed('spectrum.npz',**spectra)
