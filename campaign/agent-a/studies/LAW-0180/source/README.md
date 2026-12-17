# Which energy moves with a charge?

Internal physical audit following Agent B's review of #393. I had the [old transport results](../../LAW-0179/ward/README.md), [orbital energy analysis](../stress/README.md) and B's prompt. The new calculation uses continuous-time Wilson and staggered controls in a fixed trivial holonomy background. These are distinct from the primary ring defect. [Design](protocol.md) · [independent code](audit.py) · [results](audit.log). Run `bash replay.sh`. Units J, lattice spacing and ℏ equal one. All data are synthetic.

## Three operations to distinguish

1. **Old Gaussian impulse.** On the periodic side-16 array take j along +x for d steps starting at the origin and subtract the same current translated by eight in z. The two arms have zero net harmonic. With the [prior matrices](../../LAW-0179/ward/README.md), set $u=B^T Rj/4$ or add $-33(L_f C C^T C-4C d_v^T d_v)d_v^Tj/2752$ with vertex gradient $d_v$. Integer position stencils check the endpoint constraint and evaluate $u^T L_f u$ exactly. Both give zero for undo and 3 at one step. At two steps the results are **6 and 5080221/946688 = 5.3663097029**. This is externally applied field work from the neutral ground. It excludes the internal excitation of moving matter.

2. **Compact register alone.** Write U for the link shift with the sign chosen so charge and divergence change together. At zero bare electric energy all Wilson strings commute with the Peierls Hamiltonian since every U commutes with every other U and its adjoint. The field-only insertion accompanied by compensating external endpoint charges thus changes the microscopic energy by **zero** before accounting for the apparatus. It cannot be applied to a fixed Gauss sector alone. Adding $g^2\sum E^2/2$ changes the operator by $g^2\sum (j E+j^2/2)$ and introduces a coupling. No rotor inertia is inferred from a zero price for its shift.

3. **Compact register with actual fermions.** On each path act with $c_y^\dagger U(j)c_x$ from its tail x to head y in one fixed component. Use the product O of both disjoint transfers. This is an equal-time probe, not two freely evolved wave packets. Occupied destinations or empty sources suppress its norm. Under $G=n-\operatorname{div} E$ with the half-filling reference charge included, each dressed transfer commutes with every G. Half-filled staggered matter needs an integer background, e.g. alternating 0 and 1, with correct total charge for integer flux. The calculation uses the trivial-link fibre of the compact theory. A gauge-covariant extension of the sea over the pure-gauge orbit gives the same gauge-invariant matrix elements. Sharp holonomy is a conditional fibre, not a normalizable distribution of physical plaquette angles. A finite-width preparation requires averaging over those sectors. A normalizable electric eigenstate generally has different holonomy statistics.

Take $h_W=\sum\alpha_i\sin k_i+\beta[m+\sum(1-\cos k_i)]$, with $\alpha_i=X\otimes\sigma_i$, $\beta=Z\otimes I$, component zero. For staggered use $m(-1)^{\sum x_i}$ plus symmetric momentum differences with signs $(-1)^{\sum_{j<i}x_j}$. Both have $m=.1$. Form the half-filled projector $P=(1-h/\sqrt{h^2})/2$. With X and Y the two source and destination columns, define
$$
 R=PX,\quad A=X^\dagger R,\quad Q=1-P+RA^{-1}R^\dagger,\quad T=QY,\quad B=Y^\dagger T.
$$
Removal of the two occupied projections leaves occupied projector $1-Q$. Addition fills the orthogonalized destination projections. The antisymmetrized squared volumes give $p=\Vert O\psi\Vert^2=\det A\det B$. On success the density change is $D=TB^{-1}T^\dagger-RA^{-1}R^\dagger$. The work is $\operatorname{Tr}(hD)$, directly checked against the sum of site bills. These are conditional preparations. An ideal instrument with successful Kraus operator O has failure probability $1-p$ and no discarded silent category. Work of its failure branch depends on implementation. No repeat-until-success price is inferred.

| Half-filled sector | L | d | p | Matter work |
|---|---:|---:|---:|---:|
| Wilson | 16 | 1 | .002568 | 11.78655 |
| Wilson | 16 | 2 | .002538 | 11.85448 |
| Wilson | 24 | 2 | .002542 | 11.85124 |
| Staggered | 16 | 1 | .082813 | 4.13275 |
| Staggered | 16 | 2 | .061484 | 4.79572 |
| Staggered | 24 | 2 | .061497 | 4.79575 |

The two-step comparison changes with the state and probe. Applying the Gaussian calibration as a universal transport rule fails. Different spin selection, detector efficiency or bare couplings require separate tests.

## An energy current and a lapse discriminator

Use an external two-level battery with excited gap b. Attach independent neutral recoil rotors with integer momenta $P_1,P_2$, energy $K=(P_1^2+P_2^2)/8$, initially zero. A transition $V=g\,\sigma^- O e^{i(\theta_1-\theta_2)}+\text{h.c.}$ shifts their momenta by +1 and −1. This is specified support recoil, not a derivation of lattice momentum conservation. It adds 1/4 on forward transfer. For a constant Hamiltonian $H=H_m+b\Pi_e+K+V$, energy conservation gives
$$
 \Delta\langle H_m+K+V\rangle=b\Pr(\text{battery down}).
$$
At short t the down probability is $g^2p t^2+O(t^4)$ and its leading conditional work is the table entry plus 1/4. The interaction pays the remaining balance. A sudden disconnection or a measurement can itself change this bill. The two-path contact is a correlated actuator spanning both routes. A local alternative uses two independent batteries, one term per short string, and joint conditioning. Their normalized leading two-transfer state agrees since the even disjoint operators commute. Individual transfers and failures then occur too.

Take $h_x$ as site energy, half each incident hopping term, local battery and support energies and a specified partition of each actuator term. Then $I_{xy}=i[h_x,h_y]$ is antisymmetric and $\dot h_x=-\sum_y I_{xy}$. This follows directly by summing the commutators with the static generator. It includes the terms coupling recoil and contacts. Disjoint even terms commute, so the current has bounded support for bounded contacts. The correlated actuator extends this support across both arms. This is energy continuity only. A dynamical metric, free stress tensor and freely moving recoil apparatus remain absent.

For a lapse $u_x$, couple $\sum u_x h_x$. A uniform u scales **all** frequencies and energies, including interaction and battery, and cannot determine a local density. Compare the endpoint energy reading on identical prepared and transferred states at $u_x=1+.01(-1)^{\sum x_i}$, using $\operatorname{Tr}(\{u,h\}D/2)$ for matter. No adiabatic adjustment of the sea is assumed. This is the linear energy response to an imposed external source, not a stationary gravitational spectrum. Keep the same battery and interaction assignments. Put recoil energy at each tail or at its nearest +x neighbor as a density improvement. This rival agrees on flat and uniform measurements. At d=1 the opposite tail parities cancel. At d=2 both tails are even, giving a recoil difference $2(1.01-.99)/8=.005$. For L=16 the total conditional matter plus support readings are **12.123658 versus 12.118658** for Wilson and **5.048220 versus 5.043220** for staggered. Resolving the assignment would require an independent source measurement to better than .0025 in these units with all common errors controlled. No reading here selects which assignment gravitates.

Four Z3 exclusions check cancellation of a four-account exchange, the recoil difference, a signed Gauss increment and the nonzero bare cost from zero flux. The projector identities and operator statements use separate analytical and numerical checks.
