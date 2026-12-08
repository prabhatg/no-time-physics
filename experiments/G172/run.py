import numpy as np
from scipy.linalg import block_diag
from apparatus import X,gate,memory,plot,pointer,require,save


def run():
    plus=np.array([1.,1.])/np.sqrt(2.)
    rho=np.outer(plus,plus)
    h=gate()
    rows=[]
    for q in (0.,1/(1+np.exp(2.))):
        initial=np.kron(rho,np.kron(memory(q),memory(0)))
        for th in (0.,1.):
            mark=np.kron(pointer(th*np.pi),np.eye(2))
            for eta in (1.,.5,0.):
                sine=np.sqrt(1-eta**2)
                rotation=np.array([[eta,-sine],[sine,eta]])
                # Tensor order is path, original pointer, outside copy.
                controlled=np.kron(np.eye(2),block_diag(np.eye(2),rotation))
                for rewind in (False,True):
                    restore=controlled.conj().T if rewind else np.eye(8)
                    u=mark.conj().T@restore@controlled@mark
                    post=u@initial@u.conj().T
                    path=np.trace(post.reshape(2,4,2,4),axis1=1,axis2=3)
                    x=np.trace(path@X).real
                    pop=post.diagonal().real.reshape(2,2,2)
                    # Independently evolve amplitudes one marked path at a time.
                    rotations=[pointer(th*np.pi)[f*2:f*2+2,f*2:f*2+2] for f in range(2)]
                    expected=0.
                    checkp=np.zeros((2,2))
                    for m,pm in enumerate((1-q,q)):
                        env=[]
                        for rot in rotations:
                            amp=np.array([[rot[0,m],0j],[rot[1,m]*eta,rot[1,m]*sine]])
                            if rewind:
                                amp[1]=rotation.T@amp[1]
                            amp=rot.conj().T@amp
                            env.append(amp)
                            checkp+=.5*pm*abs(amp)**2
                        expected+=pm*np.vdot(env[0],env[1]).real
                    ptr=pop[:,1,:].sum()
                    copy=pop[:,:,1].sum()
                    rows.append(dict(thermal_q=q,phase_pi=th,copy_overlap=eta,undo_copy=int(rewind),
                        home=h,path_x=x,bright_per_launch=h*(1+x)/2,
                        final_pointer_excitation=ptr,pointer_excess=ptr-q,copy_excitation=copy,
                        independent_residual=max(abs(x-expected),abs(ptr-checkp[1,:].sum()),abs(copy-checkp[:,1].sum()))))
    save(rows)
    held=[r for r in rows if r['phase_pi']==1 and r['thermal_q']==0]
    plot([1,.5,0],{s:[r['path_x'] for r in held if r['undo_copy']==rev] for s,rev in
        [('Local inverse only',0),('Also rewind copy',1)]},'Overlap of escaped record states','Recovered path X',
        'An outside copy limits the revival of the local instrument')
    require(max(r['independent_residual'] for r in rows)<1e-10,'amplitude enumeration')
    require(all(max(abs(1-r['path_x']),abs(r['pointer_excess']),abs(r['copy_excitation']))<1e-10 for r in rows if r['undo_copy']),'global inverse controls')
    test=next(r for r in held if not r['undo_copy'] and r['copy_overlap']==0)
    require(1-test['path_x']>.25,'escaped record inhibits local recovery')


if __name__=='__main__':
    run()
