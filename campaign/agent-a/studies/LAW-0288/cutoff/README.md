# Exact cutoff test of one winding sector

**Independent adversarial calculation.** The parent proposed a three-state component and supplied the seed. This implementation reconstructs all edges and moves from the LAW-0287 rules, including both signs, axial copies, shears and periodic seams. It tests the original zero-particle Hamiltonian. The optional copy-exchange perturbation is excluded. That perturbation would let an axial link with tensions (2,4) go to (3,3) and leave the selected block.

## Exhaustion

Set L=5, all m=4. Lower m to 2 on two closed diagonal lines in the y=0 plane. From x=a the positive line starts at z=a and steps by (1,0,1). The negative line starts at z=1−a and steps by (1,0,−1). All coordinates are modulo L. The lines share one face center because 2a=0 modulo 5 has only one solution. Each line separately preserves force and all tensions are even.

Every shear needs room to increase both parallel copies on some axial bond. There is none. The crossing face alone has both diagonals available for a simultaneous increase. Lowering its four sides on either copy and raising its two diagonals gives the two neighbors. Each has only the return move. The [complete search](block.py) visits all 2250 signed moves at each of these three states and independently checks force and center parity. Changing the negative line's initial offset from 1 to 0, 2, 3 or 4 yields the same adjacency. See the [transcript](block.log).

## Energies and visibility

Write the seed first, then the two neighbors. Subtract 11928 J times the identity. The remaining diagonal is (12J,0,0), with entries −h between the seed and either neighbor. Let D=√(36J²+2h²). The exact eigenvalues are 6J−D, 0, 6J+D. The middle eigenvector is antisymmetric in the two copies. The script checks the spectral projectors symbolically.

Use the LAW-0287 segment stress for momentum q along z and V=L³. P is xx−yy, C is twice xy. Relative to the seed, both neighbors change P by

$$\Delta P=\frac{-2(1+e^{iq})+4\int_0^1 e^{iqs}ds}{\sqrt V}
=\frac{-4e^{iu}}{\sqrt V}(\cos u-\sin u/u),\qquad u=q/2.$$

C has no change. The lowest excitation, gap D−6J, is invisible in any copy-blind diagonal stress probe. At the sector ground state the connected P signal has a single line at 2D, with weight

$$W_P=\frac{8h^2}{VD^2}(\cos u-\sin u/u)^2.$$

C has zero connected weight. At h=J and q=2π/5 the visible gap is 12.3288280059380 J and the weight is 0.0000269393515613315, with Arb enclosures in the transcript. An exploratory positive control measuring (m₁−m₀)/2 at the crossing face's bottom axial x edge sees just the lower gap at weight (1+6J/D)/2.

**Scope.** This is an exact high-tension, spatially selected sector of the full cutoff Hamiltonian. The probe's q labels its Fourier readout. It does not label the energy eigenstates of the isolated component. The gap supplies no dispersion relation and no estimate of the thermodynamic ground state or low-tension spectrum. Replay independently with **python cutoff/block.py** from the study directory and compare its output to **cutoff/block.log**.
