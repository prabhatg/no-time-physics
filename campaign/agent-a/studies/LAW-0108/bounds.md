# What limits the two clock readings?

## Local conversion

Use two orthogonal ideal incident energy eigenmodes separated by δ. The accessible which-line bit x is retained. In its high-line block (x=0), swap high,n with low,n+1 for n=0 to N−1. Reserve one empty level at the top. The low-line block x=1 does nothing. The swap conserves energy exactly and permits a common output line. It is controlled, so the two orthogonal inputs still have orthogonal images globally. A blind unitary cannot do this while restoring every other degree of freedom. The nonlocal availability of x is a resource, especially if it must be sent to the absorber.

For aligned normalized amplitudes c with finite support extended by zero, the two resulting reference states have overlap

$$C=\sum_n c_n c_{n+1} \le \cos\frac{\pi}{N+1}.$$

The symmetric path matrix with half-unit neighboring entries has eigenvectors proportional to sin(πjk/(N+1)), j,k=1,...,N, by the sine addition identity and endpoint zeros. The greatest eigenvalue gives the bound. A dephased preparation has zero shift expectation. A known diagonal phase ramp changes the argument of the overlap. We use aligned amplitudes. The average added proper energy is δ/2 for equal weights. The ladder's mean before conversion is (N−1)δ/2, deducted from inert ballast. Wider ladders change the variance and the preparation resources. Equal proper mean does not imply equal ADM mean due to binding. This is a comparison at matched proper energy, with no resource accounting for the preparation of coherence.

## Partial transpose argument

Take two initial equal-superposition bits x,y. In the measured basis they do not flip. For ladder deposit s(x) equal to 0 for both branches, or to 1−x, suppose the final unobserved vector at x,y,k is

$$ \Psi_{xyk}=\tfrac12 c_{k-s(x)} U_x(k+y). $$

Here k is an orthogonal final level. Each U is a unit vector in the same Hilbert space and can include propagation, arbitrary phases, loss flags and records. The only allowed dependence on k and y inside U is their sum. This restriction follows in the held apparatus from a shared local energy and equal gaps. It need not hold for a moving receiver. Take all missing c values to be zero. Trace k and the unobserved states to get ρ. Use the trace of the negative part of its y-partial transpose P as negativity.

For each integer l define row vectors on the hidden space, with row index x,

$$ A_y(l)_x=\tfrac12 c_{l-2y-s(x)} U_x(l-y),\qquad
B_y(l)_x=\tfrac12 c_{l-1-s(x)} U_x(l-y). $$

Concatenate horizontally over l. In y-first order the diagonal blocks of P are $A_y A_y^\dagger$. Its upper right block is $B_0 B_1^\dagger$. For that block set l=k+1 in the original lower left block, keeping x and its column partner in place. For the diagonals use l=k+2y. Replacing the diagonal blocks by $B_y B_y^\dagger$ makes a positive Gram matrix Q of trace one with the same off-diagonals.

Each flattened A or B has squared norm 1/2. Each corresponding A,B pair has inner product C/2 by level translation and unit norms. The difference of their rank-one projectors has trace norm $\sqrt{1-C^2}$, by diagonalizing on their two-dimensional span. Tracing over l and the hidden state cannot increase that norm for a Hermitian difference. This follows by testing against Hermitian contractions lifted with the identity. Thus

$$ \mathcal N(\rho)=\tfrac12(\|P\|_1-1)\le\tfrac12\|P-Q\|_1\le\sqrt{1-C^2}. $$

The result applies for arbitrary guide size, duration, and clock-dependent phases within the stated form. For C≥.99 the upper limit is .141068. A reference insensitive to gravity, a different gap, a drive distinguishing y from k, or an independent support tag can violate the premises. A larger C is an overlap, not a probability that a detector is reset. For passive ladders C describes a separate conversion test on an identically prepared reference.

## Why the stronger conjecture failed

For the passive case factor out the x-dependent vectors separately for each l. The scalar block has diagonal entries $c_l^2,c_{l-2}^2$ and off-diagonal $c_{l-1}^2$. Replacing that off-diagonal by its minimum with $c_l c_{l-2}$ gives a positive matrix. The lifted off-diagonal residual has trace norm at most half its scalar size by the product bound on the two row stacks, each of Frobenius norm $1/\sqrt2$. Count both off-diagonals. Therefore

$$ \mathcal N\le\tfrac12\sum_j [c_j^2-c_{j-1}c_{j+1}]_+. $$

For log-concave amplitudes with connected support the brackets can be dropped. In this case the right side equals $(1-\sum c_j c_{j+2})/2$ and is bounded by $2(1-C)$ using the squared two-step chord inequality. The frozen conjecture dropped the positive part for every distribution. A missing level makes a term negative. The three-level endpoint test violates the conjecture in seven rows, including repeated static controls. The parity test with $U_x(l)=(-1)^{xl}$ and 257 slightly alternating amplitudes gives C=.994939 and negativity .0498753, above even 2(1−C)=.0101226. Both revised bounds hold. These are analytical arguments with numerical tests. Lean checks specified algebraic pieces only.

## Energy and the echo

Let external instantaneous flips interchange xy with its bitwise complement, dwell half a cycle on each, then restore the bits. In static sectors $M_{xy}(k)=a_x+b_x(k+y)+g(k+y)^2$ with g independent of x. The mean of $M_{xy}(k)$ and $M_{1-x,1-y}(k)$ contains a k-dependent term common to all branches. The mixed energy difference is unchanged. At the calibrated π phase one obtains negativity 1/2 for the passive device and C/2 for the shifted device. The latter follows by dephasing one member of a maximally entangled pair with overlap C.

For each pair of energies a,b, a work store initially at w must be shifted to u=w+a−b in an energy-preserving flip. The finite set of required energy levels suffices in the static model. Choose w large enough for nonnegative levels. The reverse pulse is the inverse. During the second dwell the store contributes the opposite differential phase. Total phase is that of free evolution up to a common store phase. The externally prescribed instants remain assumptions. More generally if a pulse V commutes with free motion F including the work store, then $V^{-1} F V F=F^2$. A protocol that changes the free Hamiltonian or uses a different second gate is outside this statement. A net-zero energy ledger by itself gives no such identity.

## Literature and status

[Åberg, Catalytic Coherence](https://doi.org/10.1103/PhysRevLett.113.150402) motivates finite energy translations. [Castro-Ruiz, Giacomini and Brukner](https://arxiv.org/abs/1507.01955) study gravitating quantum clocks. Those papers supply context. The particular bound above is derived here without a claim of priority. No astronomical or laboratory measurement is inferred from this apparatus.
