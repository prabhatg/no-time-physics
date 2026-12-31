# Independent challenge · Can a spectral clock determine inertia or a spatial endpoint?

I received the [gate](gate.md) and the task of attacking the calibration. No empirical fits enter this exercise. [Independent calculations](rivalcheck.py) · [log](rivalcheck.log). The extra models are exploratory. Each identifies a hypothesis that a laboratory would have to establish separately.

## Which momentum does the apparatus constrain?

For positive masses $m_C,m_X$, write $u=1-p$ and $M=p m_C+u m_X$. The two proposals obey

$$
Q-H=\frac{pu(m_C-m_X)^2}{m_Cm_XM}.
$$

An interpretation of H exists. Minimize $pP_C^2/(2m_C)+uP_X^2/(2m_X)$ at fixed *average* momentum $pP_C+uP_X=P$. Subtracting $P^2/(2M)$ leaves $pu(m_XP_C-m_CP_X)^2/(2m_Cm_X M)$. For an interior mixture the minimum requires equal velocities. A translation-invariant coherent conversion instead couples amplitudes in the same momentum sector, so setting $P_C=P_X=P$ gives Q. Distinct mode momenta would require a momentum reservoir, a drive, or a different assignment of the conserved translation generator. Recoil correlations and any momentum-dependent detuning must then be included. This distinction matters even if the two mode populations are known exactly.

## A finite-range interaction that fakes the heavy response

Use a cyclic chain with two internal levels per cell. Set lattice spacing and $\hbar$ to one. With a dimensionless twist k define $w=2(1-\cos k)$, $f(w)=w(1-w/3)^2$ and $a=8/45$. The calibration Hamiltonian is

$$
B=\begin{pmatrix}
10+\delta/2+w/2 & 1\\
1 & 10-\delta/2+w/18
\end{pmatrix}.
$$

The bare masses are 1 and 9. The exchange rival E adds $a f(w)$ to both off-diagonal entries. This real polynomial in cosine has range three cells, conserves excitation number and respects lattice translations. It needs an extra momentum-dependent conversion path. The maximum change in the off-diagonal element over the whole zone is only $32/405$. The model is positive on the illustrated detuning interval $[-8,8]$ by diagonal dominance.

At $k=0$ the entire matrix agrees for **every** detuning. Both spectra, eigenvectors and any response to detuning alone are identical. At $k=\pm2\pi/3$ both the operator and its first momentum derivative agree too. At zero detuning the mixture is half of each component. As $w=k^2+O(k^4)$ the lower and upper inverse masses follow directly.

| Matrix | Lower | Upper |
|---|---:|---:|
| B with constant exchange | 5/9 | 5/9 |
| H as a two-branch prediction | 1/5 | 1/5 |
| E with variable exchange | 1/5 | 41/45 |
| D with common contact correction below | 1/5 | 1/5 |

The measured lower curvature alone can therefore look exactly like additive mass in a coherent quantum lattice. This witness violates the gate's *constant* g premise. It has to be tested by momentum-sensitive calibration. More generally a finite set of nonzero sampled w values can be protected by replacing f with $w\prod_j(1-w/w_j)^2$. This raises the range and may require a large coupling away from those points. It is no counterexample to an independently certified short-range bound.

## The trace test and its limit

With the two fixed diagonals, the sum of branch curvatures is $1/m_C+1/m_X$ whatever the off-diagonal function. Both additive-mass predictions fall strictly short for interior mixtures and distinct masses. A measured upper branch is consequently a decisive extra reading within this class.

Rival D adds $-a f(w)I$ to B, leaving g fixed. This represents a change in same-mode hopping while the conversion apparatus is active. Both modifications E and D may be tied to the conversion switch, disappearing with it. D matches every zero-momentum scan and the extra finite calibration points, and **both** H curvatures at resonance. Its cost is changing the dressed diagonal dispersion. A calibration with the coupling removed will miss it.

There are two ways to separate D. With fixed dressing, measure the trace at finite twist while the apparatus is on, or vary detuning through the same coupler. For example at $\delta=3/2$ the lower mobile fraction is $1/5$. D gives $13/45-16/45=-1/15$ for that local curvature, against H's $5/37$. A negative curvature at that point permits a local maximum or a shifted minimum. It does not imply negative total energy. If arbitrary detuning-dependent dressing is allowed, these tests lose identifying power.

**Resolution.** At resonance E and D even match the lower dispersion through fourth order. Writing $v=af(w)$ and $d=2w/9$, their lower difference is $v+\sqrt{1+d^2}-\sqrt{(1+v)^2+d^2}=O(k^6)$. At $k=.2$ it is only $2.69\times10^{-7}$ in the chosen energy units. A Gaussian contrast with known inputs needs standard error about $7.32\times10^{-8}$ for 90% power at two-sided .05/3. An upper curvature measurement is far more efficient. The [log](rivalcheck.log) checks 30 controls and small-k convergence and compares rationalized energy differences against direct subtraction.

## Even all the energies together miss a spatial displacement

Let the physical positions of both mode arrays be fixed. Multiply the C-to-X entry by $e^{-iLk}$, the reverse by its conjugate, for integer L. This is a real-space translation of the conversion endpoint. It is unitarily similar at every k to B. Both dispersions, their group velocities, all population measurements on eigenmodes and all detuning scans coincide. The local C-to-C response also coincides. Nevertheless, the C-to-X response from cell zero to cell n becomes the original response at $n-L$ by Fourier translation. The code verifies this on 41 cells from the resolvent at energy 8. For L=0 and +1 the local real amplitude changes from .20781 to .04927 and the maximum moves one cell. This is a driven stationary susceptibility, with an external probe and known energy, rather than a first-arrival probability.

If X positions are only labels, this is exactly a relabeling. A fixed physical X sensor or a phase-sensitive reference to a second path turns it into a distinct experiment. The reading constrains a relative conversion displacement, with the ruler still supplied. Even exact spectral calibration cannot establish a common physical origin, a physical length per cell or an arrow of time.
