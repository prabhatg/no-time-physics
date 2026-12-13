# The transfer test · Work, phase and recoil on a loop

## Three independent unit transfers

At an isolated link the corrected field work in units J is $f_n-f_{n-1}$. The [ledger](ledger.csv) includes both signs, forward and reverse moves, a supplied total matter gap .5 per unit and a signed contact contribution .03125 per signed step. Source change balances their sum. This is an energy inventory with chosen offsets. It does not measure unknown offsets. If the contact is not calibrated, the requested .01 precision is already lost. In the cyclic square model an oriented probe sees +2 change to −2 at the third positive transfer even though the field work is zero. That sign check costs an independent reference, a probe coupling and a blank result.

For a second geometry connect two vertices by a short single link and a long arm of two identical serial links, all oriented from source to load. Put opposite endpoint charges ±m, and use integer circulation n so that the link fluxes are $(m+n,-n,-n)$. The magnetic plaquette term shifts circulation by one with weight −g, with its adjoint. For independent quadratic links with identical J the Hamiltonian in units J, omitting a common constant and separately accounted matter and source terms, is

$$H_m=(m+n)^2+2n^2-g(S+S^\dagger),\qquad S|n\rangle=|n+1\rangle.$$

The circulation and the charge are independent. The hopping is a magnetic interaction supplied separately. A reference framework is [Kogut and Susskind](https://doi.org/10.1103/PhysRevD.11.395). We do not derive the magnetic coupling from J.

Insert one unit on the short arm, one along the long arm, then one on the short arm. Each moves one unit of source charge to its endpoint partner with the corresponding flux raising operator. The long move is a dressed product along two edges. A microscopic resolution through an occupied intermediate vertex would add a new matter sector. In the frame of the initial n the three electric steps are

$$2n+1,\qquad 2-4n,\qquad 2n+3.$$

They sum to six at every n. Some steps release energy, so a unidirectional battery is insufficient. The final translation W sends $|0,n\rangle$ to $|3,n-1\rangle$. It intertwines the magnetic shifts. Thus

$$\boxed{W^\dagger H_3 W=H_0+6I.}$$

This holds for every circulation superposition and any fixed g. Aligned finite cutoffs must translate with the sector. A sudden exact insertion on an initial energy eigenstate shifts its field energy by 6J with no work spread. The partition functions differ by $\exp(-6J/k_BT)$ when traces exist, so the field free energies differ by 6J and entropies agree. This result excludes endpoint matter and work sources. No thermal preparation is needed for the operator identity.

### General geometry and the condition for transfer

Write A for the signed graph incidence matrix and G for a positive quadratic energy matrix. For a divergence-free circulation q the insertion j costs

$$f(q+j)-f(q)=j^\mathsf T G j+2q^\mathsf T G j.$$

Constancy over all integer circulations holds precisely when $Gj\in\operatorname{im}A^\mathsf T$. Integer fundamental cycles span the real cycle space. In the triangle, $(2,1,1)$ is an integer gradient. More generally a real minimum-energy flow need not be integer. The test fails without the required orthogonality. For any magnetic operator built from charge-independent flux translations the same shift identity then holds. A charge-dependent hopping need not commute with W.

[Multiloop calculation](mesh.csv) constructs exact sparse incidence and plaquette matrices for six open grids, including 35,904 sites, 104,446 links and 101,279 elementary faces in three dimensions. On the largest grid there are 68,543 independent cycles. With G the identity, potential minus the coordinate sum gives unit insertion on every oriented edge. This is a distributed source with 3,074 unit pairs. The exact work shift is 104,446 J. One extra unit on an edge changes the work by 4J between opposing unit circulations around a neighboring face. The calculation checks an operator identity through integer linear algebra. It does not diagonalize the many-body state space.

### Imperfect calibration

For an independent even link from [Derivation I](electric.md), let $d=4-f_2$ and $D(n)=f_{n+2}+2f_{n-1}-3f_n$. With $X=2(1+\cos\theta)$ and the limiting weighted law ν,

$$D(n)=2\Delta^2 f_n+\Delta^2 f_{n+1}
=\mathbb E_\nu[4\cos(n\theta)+2\cos((n+1)\theta)].$$

The centered difference $\Delta^2 f_n=f_{n+1}-2f_n+f_{n-1}$ gives the indicated cosine identity. Hence $-6\le D(n)\le6$ and

$$0\le6-D(n)\le d[2n^2+(n+1)^2].$$

There is also a cutoff-independent estimate. By Cauchy–Schwarz applied to $1-\cos n\theta=\sqrt{P_n}\sqrt{(1-\cos\theta)(1-\cos n\theta)}$, its mean is at most $\sqrt{d f_n}$. The geometric sum gives $\sqrt{f_{n+1}}\le\sqrt{f_n}+1$. For an initial normalized state with mean dimensionless neutral energy E, the magnetic term is bounded below by $-2|g|$. Thus

$$\|(D-6)e^{-iH_0\tau}\psi\|\le\sqrt d\left(6\sqrt{(E+2|g|)/3}+2\right).$$

Multiplying the right side by $|\tau|$ bounds the phase-corrected branch mismatch by Duhamel's formula. The estimate assumes common magnetic dynamics, negligible contacts and independent links.

## Finite loading and matter

The composite W is an ideal map. Finite dwell between the transfers gives intermediate aligned Hamiltonians $H_1'=H_0+2n+1$ and $H_2'=H_0-2n+3$. For equal dwell δ the ordered product is close to $e^{-i\delta(2H_0+4)}$. A two-integral expansion of the product error bounds its norm by $\delta^2\|[H_2',H_1']\|/2\le4|g|\delta^2$, since $[H_2',H_1']=4[H_0,n]$ and the shift changes n by one. This is uniform in aligned finite cutoffs. The cancellation is exact at g=0. Unequal dwells introduce a first-order circulation term. At $g=4,\delta=1/8$ the [operator error](pulse.csv) is .21454 at cutoff 64, under the bound .25. These prescribed dwells are diagnostics.

For an autonomous alternative put all four matter sectors in one static Hamiltonian. Couple adjacent aligned blocks by $-I/2$ with adjoints. Sector m has matter energy $m/2$ and remaining source energy $7.5-m/2-b_m$ with $b=(0,1,3,6)$. These are three fixed supplies tuned to the predicted **n=0** steps. The source schedule is a design input and cannot count as independent evidence for the work law. Add either zero or .125J final contact offset. The full energy includes the magnetic term and the off-diagonal coupling. Launch at $m=n=0$.

[Paid calculation](closed.csv) conserves 7.5J in expectation and permits reversal. At $g=1,\tau=2$ only .014055 of the state is in the three-transfer sector. At this diagnostic instant .985945 is incomplete. With exploratory 10% failed launches, 20% terminal loss and 5% sign misreading the [correct observed weight](readout.csv) is .009614 per original preparation. Reported failure to reach the end at a snapshot is not permanent failure. The isolated insertion theorem does not imply high completion, a controlled duration or a self-resetting energy source.

## Phase, force and recoil

The ideal field-only overlap $\langle\psi|e^{iH_0\tau}W^\dagger e^{-iH_3\tau}W|\psi\rangle$ equals $e^{-6i\tau}$. This phase is not automatically observable. The different endpoint charges require coherent matter transport and recombination. A source losing exactly 6J contributes the opposite relative phase. With compensated matter terms the total free-dwell phase of a recombined resonant pair is zero. Distinguishable source states left unobserved can instead remove all contrast.

A uniform coherent ladder of 24 populated levels lowered by six J-spaced steps or four 1.5J-spaced steps retains source overlaps .75 or 5/6. [Reference test](reference.csv) includes both finite preparations and the resonant cancellation control. Reading a remaining field phase uses a calibrated phase reference and interference operation. [Bias test](drift.csv) shows that equal fractional errors of two reference gaps survive their mutual comparison. Units of phase use $\hbar$ per radian and $h=2\pi\hbar$ per cycle. The study leaves the observer architecture unchanged. No device takes a timed input from these diagnostic plots.

For a dimensionless common extension X measured in lengths ℓ, prescribe a response $K(X)=1+X+X^2/2$ multiplying all electric links. This positive coefficient is a separate mechanical assumption. The gap becomes $6JK(X)$, so the instantaneous differential force is $-6J(1+X)/\ell$. At $X=\pm.01$ the predicted gaps are 6.0603 and 5.9403 J. A clamp feels the opposite reaction. The held-coordinate force integral for a duration τ is $-6(1+X)\tau$ in units $\hbar/\ell$. A physical hold needs a support.

As a separate recoil test remove the clamp, set g=0 and n=0, and put the relative coordinate in a trap $X^2/2$. The dimensionless reduced mass M is in units $\hbar^2/(J\ell^2)$. Neutral and translated potentials are $X^2/2$ and $7(X+6/7)^2/2+24/7$. Hamilton's equations or the oscillator mean equations give exact impulse differences. Starting at X=0 at rest, at τ=.5 the free impulses for M=1 and 5 are −2.19845 and −2.82804, compared with the held-coordinate integral −3. Internal forces give equal and opposite momenta of the two bodies. [Recoil table](recoil.csv) checks conserved oscillator energy for each classical launch. An actual material may change K, J and g together. The model tests sensitivity to inertia at fixed independently prescribed constitutive law.
