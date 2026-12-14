# Mechanism and calculation

## From shell energy to a controller

Use the static spherical constraints from [LAW-0108](../LAW-0108/README.md), signature −+++, G=c=1, regular center and boundary time at infinity. With areal radius r and $s_r(m)=\sqrt{1-2m/r}$, the positive-root jump is $s_r(m_{\rm out})=s_r(m)-u/r$. Squaring gives

$$F_r(m,u)=m+u s_r(m)-u^2/(2r)=r/2-[u-rs_r(m)]^2/(2r).$$

The single mathematical choice under test is where to put the energy of an internal controller. Let x and y be clock bits, k a reference level and d the step inherited from the earlier receiver. Let $m_x$ be the result of the two insertions at radii 2 and 4 in the [protocol](protocol.md). At b write $u=B+(k+qy)d$ and $K_0=u-bs_b(m_x)$. Quantize the internal motion by a finite Hermitian matrix P. Compare two time-independent generators in the same action $\int (i\hbar\psi^\dagger\dot\psi-\psi^\dagger H\psi)\,dt$,

$$H_{\rm add}=F_b(m_x,u)+P,\qquad
H_{\rm in}=b/2-(K_0+P/v)^2/(2b),\qquad
v=-\langle K_0(k=0)\rangle_{xy}/b.$$

Use the mean over four labels for the calibration of v. It normalizes the center speed in the second model to the first. Expansion gives the anticommutator $-\{K_0,P\}/(2bv)$ and $-P^2/(2bv^2)$ in addition to the static mass. The ordering is a hypothesis. Gravity is described by a static spherical energy map, not a solution for a time-dependent metric. In particular no principle here forces this operator extension or explains why apparatus supports would leave no records.

Both models conserve the generator and its variance. For dimensionless site amplitudes the probability flux into i from j is $2\,{\rm Im}(\psi_i^*H_{ij}\psi_j)/\hbar$. It reverses sign on interchanging i,j. In the bound model the squared hopping generates two-step current. Neither unitary model contains a heat bath. Zero exported heat is a boundary assumption. Entanglement after tracing the other degrees of freedom does not imply dissipation.

## Contacts and the stationary calculation

Use a ring of L internal sites. In four consecutive segments of lengths (3,1,3,1)L/8, apply the label permutations I, X on the first clock, X on both, and X on the second. Call the resulting position-controlled basis change W. In laboratory labels the kinetic term is $WPW^\dagger$. Successive links at the four cuts thus have single-bit flips. In the transformed frame the carried label i is fixed and the diagonal energy varies by segment. The four closed products of bit flips return the label. First-contact calibration assumes this ideal unit permutation. There is no measured pulse area. The lack of back-reflection for the first generator is an assumption of that dispersion.

For the initial ring let $(S\psi)_j=\psi_{j+1}$ with a sign at the seam. The Cayley generator $-i(2L\hbar/T)(S-I)(S+I)^{-1}$ is Hermitian because the shift is unitary and has no −1 eigenvalue. Reverse direction by changing its sign. In one constant segment, put $a=(E-V)T/(2L\hbar)$ with the direction sign included. The stationary eigenvector is proportional to $\cos(\theta/2)\exp[i\theta(j+1/2)]$ with $\theta=2\arctan a$ and phase accumulated from all previous segments. The sum of length times angle is an odd multiple of π. This scalar equation is monotone per orientation. It yields the packet modes. The stationary adjacent-link recurrence coexists with dense Hamiltonian matrix elements. The largest absolute kinetic energy is $(2L\hbar/T)\cot(\pi/(2L))$. Nonnegative energy would require an enormous shift in this model.

For the finite-range challenge take $P=-iL\hbar(S-S^\dagger)/(2T)$ and $S^L=iI$. The seam phase separates opposite velocities. In units of $\hbar/T$, with $a=(E-V)/L$ the adjacent transfer matrix has first row $(2ia,1)$ and second row $(1,0)$. Its two momenta are $\arcsin a$ and $\pi-\arcsin a$. Keeping both is essential. The product for an even ring has determinant one and must have trace zero to admit the twist i. Exact powers of each constant segment give its entries without stepping through millions of sites. The kinetic half-band is bounded by $L\hbar/T$. For the internal-energy hypothesis diagonalize $K_0+P/v$ this way, then transform its eigenvalues by the square. Replace rest ballast by the offset $L\hbar/(Tv)$ to make kinetic energy nonnegative. The initial proper mass already includes the offset. The worst unallocated ballast is positive in every bound run. An excitation traveling from the outer surface to a remote inner clock would need a physical messenger. Locality on this synthetic ring does not provide one.

## What the instrument reads

The positive clock input is an equal superposition of 00,01,10,11. The centered sine amplitudes are $c_n=\sqrt{2/(N+1)}\sin(\pi(n+1)/(N+1))$ before centering. For the active run use $c_{k-s_i}$ with $s_i=1-x$. Passive runs use zero deposit. The controlled preparation and its missing actuator are inherited idealizations. The label distinguishing the original lines is retained. The overlap C of the two reference preparations is $\cos(\pi/34)$ for 33 levels. This input overlap is distinct from the final return probabilities.

For a given k and initial label i solve for all retained spectral components. At time t their amplitudes carry $\exp(-iE t/\hbar)$. The packet is a normalized sine power on the first segment, expanded by a finite binomial sum. For each segment compute the full matrix of inner products between the four evolving controller states restricted to that segment. All oscillatory sums are finite geometric sums. Multiply by the reference weights, restore the segment permutations, sum over all k and segments, and divide by four. No return projection enters this density matrix. The trace of the negative part of the partial transpose is the negativity. Phase is the argument of $\rho_{11,01}\rho_{00,10}$. It is unreliable if either factor vanishes. Erasing all x coherence with a distinguishing tag gives zero negativity.

Let $A_{ik}$ be the final complex projection on the original spatial packet. The strict common score is

$$ P_{\rm common}=\frac14\sum_i\left|\sum_k c_k c_{k-s_i} A_{ik}\exp(i M_{00}(k)T/\hbar)\right|^2 . $$

The ground score substitutes $c_{k-s_i}$ for the first $c_k$ and therefore permits the previously deposited label to persist. Both tests compare to the freely evolving reference. Neither uses a fitted final phase. The original score compares to the deposited reference with no phase evolution. The packet-only score minimizes $\sum_k c_{k-s_i}^2 |A_{ik}|^2$ over i. First and middle scores minimize the corresponding segment probabilities. These are predictions for separate readouts. Observing all crossings in a single run would require record registers and their backreaction.

## The physical difference between the two recurrences

For the additive model define $J=M_{00}-M_{10}-M_{01}+M_{11}=-qd\,g$ with $g=s_b(m_0)-s_b(m_1)>0$. In ideal translation the segment lengths give mixed phase $-JT/(2\hbar)$. Both clocks are inverted for one half of a cycle, hence the linear slope in k of the common phase relative to $M_{00}$ is set by

$$a=-d(g+qd/b)/2.$$

Selecting $T=2\pi\hbar/|a|$ makes a full phase winding per reference step. With q=1 this also almost removes the clock signal. With q=.75 it leaves the measured nonzero phase. This design uses static masses only. The forecast fails for the second energy law.

For the bound generator $K(k)=K(0)+kdI$. The exact generator difference is

$$H_{\rm in}(k)-H_{\rm in}(0)=-kd\,K(0)/b-k^2 d^2/(2b).$$

It commutes with $H_{\rm in}(0)$. The bath of reference labels is therefore sensitive to the **initial spectral distribution** of K, even when the controller spends balanced fractions at each clock. A narrow incident momentum distribution centers that spectrum at the incident label. To rephase both single-clock slopes, set $Tdg/\hbar=2\pi$ and $Tqd^2/(b\hbar)=2\pi$. The solution has $q=bg/d$. The ideal static mixed phase is $2\pi q$ modulo $2\pi$. Fractional q preserves entanglement. Perfect rephasing of the full momentum distribution does not follow. Its residual dispersion is included in the simulation. This construction derives a targeted alternative after an earlier failure. The unflipped comparator already gives the same leading phase.

## Scope and literature

The framework supplies the quantum action, ℏ, bit operations, spherical constraint, rest masses, supports, band, seam twist and readout convention. It derives neither these inputs nor the selection of the gravitational ordering. The physical context includes [finite autonomous clocks](https://arxiv.org/abs/1607.04591), [scattering as a work source](https://arxiv.org/abs/2108.13369) and [gravitating clocks](https://arxiv.org/abs/1507.01955). The ring is a constructed comparison and has no established laboratory scale. The two Hamiltonians here are candidates. They are not inferred from those papers.
