"""G87. Joint stationary writer, commit line, port and finite receipt receiver."""
import argparse
import csv
import os
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix, diags, eye, kron
from scipy.special import jv
from scipy.sparse.linalg import expm_multiply

import g86_model as prior

X = np.arange(-360, 451)
prior.X, prior.N = X, len(X)
L = 14
M = prior.PTS * (L + 1)
ACK_LEFT = 91
CUT = X >= 92
PORTS = {'reflected': X <= -25, 'unresolved': (X > -25) & (X < 150), 'transmitted': X >= 150}
GATES = [105., 145., 195., 216.]
PACKETS = {'reference': np.pi / 2, 'held': np.pi / 2 - .22}
SWAP = np.array([[0., 1., 0.], [1., 0., 0.], [0., 0., 1.]])
RECEIVER = np.array([[0., 0., 0.], [0., 0., 1.], [0., 1., 0.]])
STATE_DIR = Path(os.environ.get('G87_STATE_DIR', '../g87_states'))
CACHE = Path(os.environ.get('G87_CASE_DIR', '../g87_cases'))

def csv_write(target, rows):
    with open(target, 'w', newline='') as stream:
        wr = csv.DictWriter(stream, fieldnames=list(rows[0]))
        wr.writeheader()
        for row in rows:
            wr.writerow({k: f'{v:.13e}' if isinstance(v, (float, np.floating)) else v
                         for k, v in row.items()})

def base(mirror, original):
    h, pot = prior.assembly(L, original)
    onsite = mirror * (X == 125)
    pot += onsite[:, None, None] * np.eye(6)
    return (h + diags(np.repeat(onsite, M), format='csr')).tocsr(), pot

def joint(h, kappa, enabled=True):
    ident3 = eye(3, format='csr')
    full = kron(h, ident3, format='csr')
    if enabled:
        # Replace both directions of exactly one carrier bond by -S and -S†.
        v = np.zeros(len(X)-1)
        v[X[:-1] == ACK_LEFT] = 1.
        cut = diags([v, v], [-1, 1], format='csr')
        full += kron(kron(cut, eye(M)), csr_matrix(np.eye(3)-SWAP), format='csr')
    if kappa:
        full += kron(eye(h.shape[0]), csr_matrix(kappa*RECEIVER), format='csr')
    full.eliminate_zeros()
    assert (full-full.T).nnz == 0
    return full

def lift(v, enabled):
    v = v.reshape(len(X), 6, L+1)
    out = np.zeros((*v.shape, 3), complex)
    out[..., 0] = v
    if enabled:
        out[CUT, ..., 1] = v[CUT]
        out[CUT, ..., 0] = 0
    return out

def initial(packet):
    v = prior.init(L, PACKETS[packet]).reshape(len(X), M)
    v[CUT] = 0
    return (v / np.linalg.norm(v)).ravel()

def chebyshev_states(h, v, times):
    # One Chebyshev sequence serves all gates; a Gershgorin enclosure bounds its argument.
    center_site = h.diagonal()
    off = np.asarray(abs(h).sum(axis=1)).ravel()-abs(center_site)
    lower = np.min(center_site-off)
    upper = np.max(center_site+off)
    center, radius = .5*(lower+upper), .5*(upper-lower)+1.e-11
    shifted = ((h - diags(np.full(h.shape[0], center),format='csr')) / radius).tocsr()
    t = np.array(times)
    z = radius*t
    maximum = np.ceil(z + 15*np.cbrt(z+1) + 34).astype(int)
    n = np.arange(maximum.max()+1)
    coeff = jv(n[:,None], z[None,:])*((-1j)**(n%4))[:,None]
    coeff[1:] *= 2
    coeff *= np.exp(-1j*center*t)
    previous, current = v, shifted @ v
    result = [coeff[0,j]*v + coeff[1,j]*current for j in range(len(t))]
    for i in range(2,len(n)):
        previous, current = current, 2*(shifted @ current)-previous
        for j in np.flatnonzero(i<=maximum):
            result[j] += coeff[i,j]*current
    return result

def score(state, shared):
    p = abs(state)**2
    total = p.sum()
    ack = p[...,1:].sum()
    rows = []
    for port, mask in PORTS.items():
        d = p[mask]
        rows.append(dict(**shared,port=port,probability=d.sum(),commit=d[:,:,1:,:].sum(),
                         ack=d[...,1:].sum(),capture=d[...,2].sum(),ack_and_commit=d[:,:,1:,1:].sum(),
                         all_ack=ack,all_downstream=p[CUT].sum(),all_capture=p[...,2].sum(),
                         all_edge=p[:4].sum()+p[-4:].sum(),norm_residual=total-1))
    assert abs(sum(r['probability'] for r in rows)-1)<1e-8
    return rows

def case(packet, mirror, original=0., audit=False):
    CACHE.mkdir(parents=True,exist_ok=True)
    v = initial(packet)
    h,potential = base(mirror,original)
    gates = [180.] if original else GATES
    rows,checks = [],[]
    kappa = .10
    for kind in ('base', 'finite'):
        if kind=='finite' and original: continue
        if kind=='base':
            generator = h
            v0 = v
        else:
            generator = joint(h,kappa)
            v0 = lift(v,False).ravel()
        assert (generator-generator.T).nnz==0
        energy = np.vdot(v0,generator@v0).real
        states = chebyshev_states(generator,v0,gates)
        for t,z in zip(gates,states):
            dz = -1j*(generator @ z)
            norm_error = abs(np.vdot(z,z).real-1)
            energy_error = abs(np.vdot(z,1j*dz).real-energy)
            assert norm_error<1e-8 and energy_error<1e-8
            for model in (('disabled','parity') if kind=='base' else ('finite',)):
                if kind=='base':
                    u = lift(z, model=='parity')
                    du = lift(dz, model=='parity')
                else:
                    u = z.reshape(len(X),6,L+1,3)
                    du = dz.reshape(u.shape)
                shared=dict(packet=packet,mirror=mirror,original=original,model=model,gate=t)
                rows.extend(score(u, shared))
                checks.append(dict(**shared,test='norm',residual=norm_error))
                checks.append(dict(**shared,test='energy',residual=energy_error))
                if packet=='reference' and t==216. and mirror==8.:
                    STATE_DIR.mkdir(parents=True,exist_ok=True)
                    np.savez_compressed(STATE_DIR/f'{model}.npz',name=model,u=u,du=du,
                                        initial=lift(v,False),potential=potential,
                                        kappa=kappa if kind=='finite' else 0.,ack_enabled=(model!='disabled'))
        if audit and kind=='finite':
            # An independent Taylor-action propagator, not the scoring approximation.
            t = gates[-1]
            np.random.seed(870021)
            A = (-1j*t)*generator
            alt = expm_multiply(A, v0, traceA=A.diagonal().sum())
            error = np.linalg.norm(alt-states[-1])
            checks.append(dict(packet=packet,mirror=mirror,original=original,model='finite',
                               gate=t,test='independent_full_state_l2',residual=error))
            assert error < 1e-8,error
    stem = f'{packet}_{mirror:g}_{original:g}'
    csv_write(CACHE/f'records_{stem}.csv',rows)
    csv_write(CACHE/f'checks_{stem}.csv',checks)
    print('completed',stem,flush=True)

def parse():
    p = argparse.ArgumentParser()
    p.add_argument('packet', choices=PACKETS);p.add_argument('mirror',type=float)
    p.add_argument('--original',type=float,default=0.);p.add_argument('--audit',action='store_true')
    return p.parse_args()

if __name__=='__main__':
    args = parse()
    case(args.packet,args.mirror,args.original,args.audit)
