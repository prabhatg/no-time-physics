"""Post-score positive trapping regression with a rational graph observability witness."""
import numpy as np

from first_click import balance, timed

MODULUS = 1_000_003  # Prime; lower bound on rational rank from rank modulo this prime.


def modular_rank(rows):
    """Row-reduce over F_p. An independent minor modulo p is nonzero over Q."""
    matrix = [list(map(int, row)) for row in rows]
    rank = 0
    for col in range(len(matrix[0])):
        nz = next((i for i in range(rank,len(matrix)) if matrix[i][col]%MODULUS),None)
        if nz is None:
            continue
        matrix[nz],matrix[rank] = matrix[rank],matrix[nz]
        inv = pow(matrix[rank][col],-1,MODULUS)
        pivot = [(v*inv)%MODULUS for v in matrix[rank]]
        for i in range(rank+1,len(matrix)):
            coeff=matrix[i][col]%MODULUS
            if coeff:
                matrix[i]=[(u-coeff*v)%MODULUS for u,v in zip(matrix[i],pivot)]
        rank += 1
        if rank==len(matrix):
            break
    return rank


def regression():
    # Graph-space (no chain), position-major, exact integer scaled H = 3 H_graph.
    graph = np.zeros((24,24),dtype=np.int64)
    for path in ((0,2,3,4,1),(0,5,6,7,1)):
        for a,b in zip(path,path[1:]):
            for j in range(3):
                graph[3*a+j,3*b+j] = graph[3*b+j,3*a+j] = -3
    for pos,j,w in ((2,1,2),(3,2,3),(5,1,2),(7,2,3)):
        graph[3*pos,3*pos+j] = graph[3*pos+j,3*pos] = w
    witness = np.array([-2,0,0, 0,0,0, 0,-3,4, 0,0,0, 0,3,-4, 0,3,-4,
                        4,0,0, 0,-3,4],dtype=np.int64)
    port = np.eye(24,dtype=np.int64)[3:6]
    assert np.all(graph@witness==0) and np.all(port@witness==0)
    assert witness@witness==120 and witness[0]**2==4
    obs=[]
    power=port.copy()
    for _ in range(24):
        obs.extend(power)
        power=(power@graph)%MODULUS
    rank=modular_rank(obs)
    assert rank==23
    arms=('AB.','A.B')
    groups,dark,details=balance(arms,(1,1,1),.5)
    alt,history=timed(arms,(1,1,1),.5,dark)
    matrix_error=max(np.max(abs(groups[k]-alt[k])) for k in groups)
    err=max(abs(dark-1/30),abs(groups['near'].trace().real+groups['far'].trace().real-29/30),
            abs(history[-1]["survival"]-1/30),matrix_error)
    return dict(upper=arms[0],lower=arms[1],a=1,b=1,c=1,kappa=.5,exact_dark="1/30",
                graph_observability_rank=rank,zero_mode_norm_squared=int(witness@witness),
                squared_launch_overlap_numerator=int(witness[0]**2),infinite_dark=dark,
                near=groups["near"].trace().real,far=groups["far"].trace().real,
                finite_cutoff=history[-1]["t"],finite_survival=history[-1]["survival"],
                matrix_error=matrix_error,max_error=err,passed=int(err<1e-8))
