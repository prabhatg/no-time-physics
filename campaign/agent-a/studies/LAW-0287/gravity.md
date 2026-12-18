# Two shear signals and a spectral obstruction

## What the detector reads

For each edge starting at x with displacement r use the segment integral

$$S_{ij}(q)= V^{-1/2}\sum_b m_b r_i r_j\int_0^1 e^{iq\cdot(x+ur)}\,du.$$

For allowed torus momenta, contraction with iq gives endpoint differences, hence zero by force balance. The segment prescription is essential to this exact continuum divergence. The two probes at q along z are P=Sxx−Syy and C=2Sxy. They have the same external normalization. A different stress improvement or a nonlocal conversion into a metric changes the question.

## A positive finite test

Start at zero tension with no matter. At transfer distance t insert P or C, propagate a further s/2, and form the Gram against its reflection. Thus each column is exp(−sH/2) O exp(−tH)|0⟩. Both means vanish by tension reversal. At s=0 both norms are strictly positive for t>0 and q=2π/L. The heated state has positive components on each directly reachable shift, by the positive path expansion. A doubled xz square has only P, a doubled xy shear only C. This also proves linear independence at all finite s since the last exponential is invertible. **Inertia (2,0,0)** in positive, negative, zero order. This is a two-column result, not a count of propagating degrees of freedom.

For s=0 divide the Gram by (th)² and take t→0. The exact diagonal entries are

$$p=32[2(\cos u-\sin u/u)]^2,\qquad
c=2(32\sin^2 u)^2,\qquad u=q/2.$$

The off-diagonal vanishes at this order. An undoubled xz square contributes 1+exp(iq) minus twice the integral over one vertical interval. There are two planes, two copies and two signs, then the doubled amplitude is squared. The undoubled xy shear gives 4(exp(iq)+exp(−iq)−2). The remaining moves vanish in these channels. The [integer audit and Arb intervals](stress.log) check these coefficients for all nine types. With squares alone C remains zero on the whole reachable vacuum component by additivity, and the inertia becomes (1,0,1). The ratio c/p approaches **144** since p/q⁴→8/9 and c/q⁴→128. Equal leading strengths fail. In the electric Hamiltonian the individual shifted configurations cost 12J and 88J respectively. These give the two exponential decay scales in the coefficient of h² for fixed t,s, via the factors
$[(1-e^{-tD})/D]^2 e^{-sD}$ multiplying h²p or h²c with the corresponding D. They are bare energies. No interacting pole mass follows.

## Why changing the move coefficients alone cannot fix a local metric

**Analytical result with Lean algebra.** Consider any uniformly bounded set of compact, force-balanced moves per cell with bounded range, bounded amplitudes and bounded operator norms. The diagonal energy may be arbitrary. Use a local lift for every move, including those across a seam. A fixed strength change, additional compact shears and local matter dressing all obey the following test.

1. A move w does zero virtual work against every displacement field, by summing the forces. Testing a linear field gives zero integrated change in S. Testing a quadratic field gives $M_{ijk}+M_{ikj}=0$, where $M_{ijk}=\sum_b w_b r_i r_j(x_k+r_k/2)$. Symmetry in i,j and cycling give three pair sums equal to zero, so every first moment vanishes. The statements concern differences between configurations. A uniform prestress on a torus need not vanish.
2. With R the maximum distance from a local center to the segments, Taylor's integral remainder gives $|\Delta O|\le |q|^2 R^2\sum |w_b|\,|r|^2/(2\sqrt V)$ for either probe. Constant and linear terms have canceled. The estimate is independent of where a compact move is translated.
3. For a normalized ground vector g define $M_1(O)=\sum_n(E_n-E_g)|\langle n|O|g\rangle|^2$. Positivity and the exact identity

$$M_1(O)+M_1(O^\dagger)=\langle g|[O^\dagger,[H,O]]|g\rangle$$

give a uniform bound. A term −h(T+T†) contributes $h|\Delta O|^2\langle T+T^\dagger\rangle$, bounded above by $2h|\Delta O|^2$. This uses the diagonal probe and a fixed change on every transition of T. Hard cutoff projectors commute with the probe. Summing O(V) terms yields **$M_1(O)\le K |q|^4$** with K independent of L. Degenerate ground states pose no problem. The same argument applies in the specified matter sector.
4. A pole of energy at least v|q| thus has weight at most $(K/v)|q|^3$. A canonically normalized free metric coordinate with quadratic kinetic coefficient Z has oscillator weight $1/(2Z\omega)$ in units ℏ=1, hence a constant energy-weighted contribution. No nonvanishing, momentum-independent conversion of this stress to that coordinate survives the bound. This is stronger than unequal bare energies.

**Surviving competitor.** A curvature-like reading proportional to q² times an underlying metric gives exactly the allowed q⁴ budget for a relativistic pole. Inverting q² is nonlocal, leaves the zero mode undetermined and needs an operational source coupling. An extra metric with the same records survives. Test the energy-resolved spectrum at several q after calibrating the detector. Seek weight proportional to q³ at linear energy and a common residue after division by q⁴ in the energy-weighted spectrum, then challenge the same coupling with a static source. The bound alone proves neither existence nor equality. A gapped response can obey it as well. The old six continuum kernel conditions have not been derived.

The [Lean file](Planes.lean) checks the finite quadratic-work decomposition, three-moment cancellation, commutator entry, real kernel sum, weighted ceiling and pole inequalities. Complex phases in the operator identity, Taylor's estimate, spectral resolution and the lattice-to-sum translation are analytical arguments here.
