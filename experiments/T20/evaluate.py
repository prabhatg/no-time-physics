"""Simulate physical control gates on the full path × material × marker space."""
import numpy as np
from scipy.linalg import expm

HADAMARD = np.array([[1,1],[1,-1]]) / np.sqrt(2)
P_UP,P_LOW = np.diag([1.,0.]),np.diag([0.,1.])
IDENTITY = np.eye(12)
PATH_BS = np.kron(HADAMARD,np.eye(6))


def rotation(label):
    i, theta = (1,np.arctan2(3,4)) if label=="A" else (2,np.arctan2(5,12))
    exchange = np.zeros((3,3))
    exchange[0,i] = exchange[i,0] = 1
    return expm(-1j*theta*exchange)


def circuit(upper,lower,k,record,phase_reference=0.0):
    psi = np.zeros(12,complex)
    psi[0] = 1
    psi = PATH_BS @ psi
    # Implement every physical contact as a full path-controlled material gate.
    for path,word in enumerate((upper,lower)):
        proj,other = (P_UP,P_LOW) if path==0 else (P_LOW,P_UP)
        for label in word:
            gate = np.kron(other,np.eye(6)) + np.kron(proj,np.kron(rotation(label),np.eye(2)))
            psi = gate @ psi
    plate = expm(1j*np.arctan2(4,3)*np.kron(P_LOW,np.eye(6)))
    for _ in range(k):
        psi = plate @ psi
    psi = expm(1j*phase_reference*np.kron(P_LOW,np.eye(6))) @ psi
    if record:
        flip = np.array([[0,1],[1,0]])
        write = np.kron(P_UP,np.eye(6)) + np.kron(P_LOW,np.kron(np.eye(3),flip))
        psi = write @ psi
    return (PATH_BS @ psi).reshape(2,3,2)


def material(psi,port,marker):
    # The columns label orthogonal marker records; discarded records add in density.
    amplitudes = psi[port]
    if marker == "read_upper":
        amplitudes = amplitudes[:,0:1]
    elif marker == "read_lower":
        amplitudes = amplitudes[:,1:2]
    return amplitudes @ amplitudes.conj().T
