"""Post-score exact dark-state control independent of the route search and B readout."""
from fractions import Fraction as F
from modal import dark_rank, entries


def run():
    # Internal-major basis: six consecutive arm sites, launch, then port.
    # Scale the zero-energy eigenvector by 4 to give integer entries.
    vector = [0, 0, 0, 0, 4, 0,-2,0, -3,0,3,3,0,-3,0,0, 4,0,-4,-4,0,4,0,0]
    words, bonds = ("AB.","A.B"), (F(1),F(1),F(1))
    size, edges = entries(*words, bonds, 0)
    hvec = [F(0)]*len(vector)
    for p,q,v in edges:
        hvec[p] += v*vector[q]
        hvec[q] += v*vector[p]
    assert hvec == [0]*24
    assert all(vector[7+size*j] == 0 for j in range(3))
    rank, _ = dark_rank(*words,bonds)
    assert rank == 23
    # Nonzero minor modulo the prime proves rational Krylov rank >=23.
    # The port-orthogonal zero-energy eigenvector gives rank <=23.
    # All no-click states vanish on the chain and hence at the port. Thus
    # this is the entire invisible eigenspace of the 32-site Markov receiver.
    norm2 = sum(c*c for c in vector)
    launch_overlap = F(vector[6]**2,norm2)
    assert norm2 == 120 and launch_overlap == F(1,30)
    print(f"Krylov rank {rank}. Exact dark launch mass {launch_overlap}. "
          f"Total first-click mass {1-launch_overlap} at every positive detector rate.")


if __name__ == "__main__":
    run()
