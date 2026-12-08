"""Small independently assembled matrix checks of the crossing rule and spare-register reset."""
import csv
from itertools import product

import numpy as np
from scipy.linalg import norm

from g87_audit import energy_density


def reset_and_cut_tests():
    n = 5
    cut = 2
    exchange = np.eye(3)[[1, 0, 2]]
    capture = np.zeros((3, 3))
    capture[1, 2] = capture[2, 1] = 1
    rng = np.random.default_rng(87031)
    # Nonzero bond and receiver coherences make a nontrivial work check.
    psi = rng.normal(size=(n, 3)) + 1j*rng.normal(size=(n, 3))
    psi /= norm(psi)
    probabilities = abs(psi)**2
    spare_initial = np.array([1., 0., 0.])
    before = np.einsum('xa,b->xab', psi, spare_initial)
    after = before.transpose(0, 2, 1)
    rails = np.diag(-np.ones(n - 1), 1)
    rails += rails.T.copy()
    gauge = np.eye(3*n)
    for x in range(cut+1,n):
        gauge[3*x:3*x+3,3*x:3*x+3] = exchange
    base = np.kron(rails, np.eye(3))
    aligned = np.eye(3*n)[:, np.r_[0:3*(cut+1):3, 3*(cut+1)+1:3*n:3]]
    projector = aligned@aligned.T
    checks = []
    for armed, kappa in product((False,True),(0.,.10)):
        active = np.eye(3) if not armed else exchange
        gate = np.zeros((3*n,3*n))
        l = slice(3*cut,3*(cut+1))
        r = slice(3*(cut+1),3*(cut+2))
        gate[l,r] = -active
        gate[r,l] = -active.T
        material = np.kron(np.eye(n),kappa*capture)
        actual = base + material
        actual[l,r] = gate[l,r]
        actual[r,l] = gate[r,l]
        joint_h = np.kron(actual,np.eye(3))
        measured = (np.vdot(after,joint_h@after.ravel()) - np.vdot(before,joint_h@before.ravel())).real
        predicted = -np.vdot(psi, material@psi.ravel()).real
        if armed:
            predicted -= np.vdot(psi, gate@psi.ravel()).real
        assert abs(measured-predicted) < 1e-12
        assert np.allclose(abs(after[:,0,:])**2, probabilities)
        checks.append((f'reset_work_residual_{armed}_{kappa}', measured-predicted))
        if armed and kappa==0:
            err = norm(actual - gauge@base@gauge.T)
            assert err < 1e-12
            checks.append(('isolated_gate_gauge_residual',err))
        if armed:
            departure = norm(projector@actual-actual@projector,2)
            assert abs(departure - kappa) < 1e-12
            checks.append((f'aligned_sector_commutator_norm_{kappa}', departure))
    return checks


def check_density():
    # Nontrivial test at every interacting site using a direct Hamiltonian
    # application, including correlated carrier, token and ACK labels.
    rng = np.random.default_rng(87032)
    x = np.arange(-360, 134)
    a = rng.normal(size=(len(x),6,3,3)) + 1j*rng.normal(size=(len(x),6,3,3))
    a[x<0] = 0
    a /= norm(a.ravel())
    potential = rng.normal(size=(len(x),6,6))
    potential = .5*(potential+potential.transpose(0,2,1))
    kap = .10
    h_a = np.einsum('xij,xjta->xita',potential,a)
    for site in range(len(x)-1):
        flip = [1,0,2] if x[site] == 91 else [0,1,2]
        h_a[site] -= np.take(a[site+1], flip, axis=-1)
        h_a[site+1] -= np.take(a[site], flip, axis=-1)
    h_a[...,1] += kap*a[...,2]
    h_a[...,2] += kap*a[...,1]
    h_a[:,:,1,:] += .32*a[:,:,2,:]
    h_a[:,:,2,:] += .32*a[:,:,1,:]
    profile = np.hanning(11)[1:-1]
    profile *= np.pi/profile.sum()
    for site in range(48,57):
        idx = int(np.flatnonzero(x==site)[0])
        h_a[idx,2:,0] += profile[site-48]*a[idx,2:,1]
        h_a[idx,2:,1] += profile[site-48]*a[idx,2:,0]
    _, en, _ = energy_density(a, potential, kap, True, True)
    residual = en.sum() - (3.45+np.vdot(a,h_a).real)
    assert abs(residual) < 1e-12
    return [('arbitrary_state_density_closure', residual)]


if __name__=='__main__':
    rows = reset_and_cut_tests()+check_density()
    with open('audit_checks.csv','w',newline='') as stream:
        out = csv.writer(stream)
        out.writerow(('test','value'))
        out.writerows(rows)
