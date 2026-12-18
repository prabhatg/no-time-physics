# Does one lattice protect both particles at one loop?

**Only the leading speed survives this test.** For the critical, minimally gauged field in [the transfer calculation](transfer.md), the hard logarithms of the two projected squared poles differ by $14/15$ in units of $e^2\ln(1/\mu)/(8\pi^2)$. This is a one-loop matching result in lattice units. A finite-scale coefficient depends on the projection. A real charged excitation in the infrared needs its dressing, mass, soft radiation and matching to an observable. The cutoff in this calculation is not an observed energy.

## Vertices and critical surface · analytical

Take unit lattice spacing, weak coupling about trivial links, Feynman gauge and infinite volume. Write $X_i(k)=(\sin k_i,1-\cos k_i)$, $H=X^2$, with the eight components contracted into Clifford generators when needed. The photon propagator is $\delta_{ij}/H$. Use the bilinear dot product even at complex external momentum. Integrals below use $d^4k/(2\pi)^4$ over one Brillouin zone. The link midpoint vertex divided by $ie$ is the unit vector $A_i=(\cos(p_i+k_i/2),\sin(p_i+k_i/2))$ in plane i. Contraction with $2\sin(k_i/2)$ and summation gives $X(k+p)-X(p)$.

Suppress $e^2$. Expanding the inverse of the averaged fermion propagator gives the tadpole minus the iterated first derivative. Each rainbow Clifford product reflects in $A_i$. In plane i the reflected vector is $X_i(k+2p)-X_i(p)$, and the three other reflections reverse that plane. Thus

$$
\delta X=\int\frac{3X(k+p)+X(p)-X(k+2p)}{H(k)H(k+p)}
 +\tfrac12 X''(p) I,\qquad I=\int1/H.
$$

The double prime differentiates each plane in its own coordinate. At zero momentum the induced even vector per direction is $2\int(1-\cos k_i)/H^2+I/2=3I/4$. A longitudinal propagator insertion gives $-I/8+I/8=0$ by the vertex identity and the corresponding seagull. [Arb](heat.log) gives $I=0.15493339023106$ within $4\times10^{-16}$. At the illustrative $e^2=4\pi/137$, the induced coefficient is 0.01065849 and the leading untuned gap is 0.02131698. Retain a bare subtraction $\rho=-3e^2 I/4+O(e^4)$. This tuning matters even though the squared mass starts at fourth order in e.

## Projecting the inverse poles · analytical

Set $p=(P,i\,2\operatorname{asinh}(\sin(P/2)),0,0)$, so $H(p)=0$. Evaluate the inverse corrections on this tree shell. At fourth order the conversion from inverse shift to squared energy shift has factor one after removal of lower orders. Write $H'=H(k+p)$ and $H''=H(k+2p)$ in this paragraph. In $2X(p)\cdot\delta X$ the seagull, common even subtraction and field renormalization are proportional to $H(p)$. The rainbow numerator reduces by the chord identity to $4H'-3H-H''$. Since $H''+H=2H'+4\sum_i\cos(k_i+p_i)(1-\cos p_i)$, the difference of single denominators integrates to zero. Reflect $k\mapsto-k-p$. The remaining projected numerator is

$$4\sum_i(1-\cos k_i)(1-\cos p_i).$$

The longitudinal double-vertex term contracted into $X(p)$ reduces to $H' X(p)\cdot X(k+p)$ before dividing by $H^2 H'$. After integration it vanishes by symmetry on this shell, as does the longitudinal tadpole. In the transverse z photon bubble the trace of the two vertices and propagator numerators gives $16[2\sin^2 k_z-(H+H'-H(p))/2]$. The closed-loop sign follows by twice differentiating $-\log\det D$. Subtract zero momentum including the seagull. The compact pure-gauge tadpole renormalizes the plaquette kernel and vanishes here. What remains is the change in $32\sin^2 k_z/(HH')$.

Use periodic shifts at real momentum, continuing Taylor coefficients at zero with an IR regulator. No finite contour shift through a massless pole is required. In the **projection prescription** for the two reduced kernels replace each H by $D=H+\mu^2$ and differentiate at zero before taking small μ. Equivalently use equal denominators for the vector projection and retain the zero-momentum subtraction. With a massive Dirac trace the extra scalar numerator in the photon diagram completes the shifted denominators. A regulator on the reduced kernels need not preserve all off-shell gauge identities. Terms suppressed by $\mu^2/k^2$ in the hard region can affect the finite part. The logarithms below also follow from the massless shell directly. [Numerical vertex check](vertices.log) uses the matrices at 243 internal and external momentum pairs.

## Sign for the entire projection family

Let $s_i=\sin k_i$, $c_i=\cos k_i$, $B=c_x-c_y$, $S=s_x^2+s_y^2$, $U=s_x^2-s_y^2$, $Z=s_z^2$, $Q=s_x^4-6s_x^2s_y^2+s_y^4$. Expand the shifted denominator by adding

$$2(s_x+i s_y)P+B P^2+(-s_x/3+i s_y/6)P^3-BP^4/12+O(P^5).$$

After symmetrizing the integrals the fourth-order coefficients are

$$F=\int(2B^2/D^3-8BU/D^4),\quad
G=32\int Z[(B^2-S)/D^4-12BU/D^5+16Q/D^6].$$

Integrate the divergence of $(s_x B,-s_y B)/D^n$ to obtain $2n\int BU/D^{n+1}=\int(B^2-S)/D^n$. Use $(s_x^3-3s_xs_y^2,s_y^3-3s_y s_x^2)/D^5$ to obtain $10\int Q/D^6=3\int BU/D^5$. Both work with a factor Z. One z integration by parts gives

$$
F=\int\frac{2B^2+4S}{3D^3}>0,\qquad
G=\frac{16}5\int\frac{Z(B^2-S)}{D^4}
=\frac8{15}\int\frac{c_z(B^2-S)}{D^3}
=\frac{128}5\int\frac{ZBU}{D^5}<0.
$$

For the last sign pair x and y simultaneously with their π shifts. Then $BU=-B^2(c_x+c_y)$ reverses and the smaller denominator multiplies the negative term. The paired difference of inverse fifth powers strictly increases as the common positive offset decreases except on zero sets. Consequently F increases and G decreases toward the infrared. Positive weights of additional copies of this same charged matter only enhance the photon sign. An opposite statistics weight, a different vertex or gauge self-interactions evade that argument. It gives no non-Abelian theorem.

**Exact angular check.** On the unit three-sphere the leading reduced logarithms are $(4/3)\langle x^2+y^2\rangle=2/3$ and $-(8/15)\langle x^2+y^2\rangle=-4/15$. Independently [angles.py](angles.py) averages the unreduced homogeneous terms using even moments $\prod_i(1/2)_{j_i}/(2)_{\sum j_i}$ for powers $2j_i$. The apparently power-divergent angular average vanishes. Photon logarithm pieces are $32(-1/12+1/8-1/20)$. The leading infrared logarithm comes from $\mu\ll |k|\ll1$.

## Finite matching and a conditional threshold

![Opposite projections with a single tilt calibration](matching.svg)

| μ | F | G | r needed for a match |
|---:|---:|---:|---:|
| .1 | .02540883 | −.00616255 | .00579179 |
| .03 | .03559794 | −.01017636 | .00839733 |
| .01 | .04487707 | −.01388057 | .01077913 |
| .001 | .06431929 | −.02165628 | .01577228 |
| .0001 | .08376102 | −.02943296 | .02076551 |

[Certified Arb balls](heat.log) bound integration and rounding. [Independent midpoint grids](angles.log) at μ=.1 reduce the discrepancy from .00285 at 16 cells per full axis to below $4\times10^{-10}$ at 192. Use $1/D^3=\int_0^\infty t^2 e^{-Dt}dt/2$ and factorize each axis with $e^{-2t}I_j(2t)$. On each panel the Taylor disk of radius three half-widths lies in the right half-plane except the first disk with real part ≥−1. Each scaled Bessel factor has modulus ≤1 or ≤exp(4) by its angular integral. [heat.py](heat.py) uses the resulting Cauchy remainder through degree 95 twice times the panel length for the integral and positive Gauss rule. The massive tail integrates $4t^2 e^{-\mu^2 t}$ exactly as a bound. For the massless tadpole each factor is bounded by $\sqrt{\pi}/(4\sqrt t)$ using $1-\cos u\ge 2u^2/\pi^2$. The tail is ≤$\pi^2/(256T)$.

Write the axial energies squared as $P^2+m^2-aP^4$ for matter and $P^2-bP^4$ for light in lattice units. Here a denotes a coefficient, with spacing written ℓ. Through first order in $r=O(e^2)$,

$$a=1/6-e^2 F+r/2,\qquad b=1/6-e^2 G.$$

Thus $r=2e^2(F-G)$ works once. Holding the .03 value fixed leaves $b-a=0.00368747547495$ at .001. The impossibility applies to a fixed tree correction added to these projections at two subtraction scales. A running coefficient in an effective theory and a physical momentum-dependent prediction require separate matching. Varying μ alone is not an experiment.

At r=0, $b>a>0$ in the table. For a photon converting with daughter product of momentum fractions u, the leading threshold function $u[a(1-3u)-b]$ is negative. Compare the [Wilson result](../LAW-0294/lattice.md) where the opposite sign opened conversion. For emission with outgoing charged fraction y, high energy collinear conservation requires

$$m^2/P^4\le y[(b-a)(1+y^2)-(2b+a)y].$$

At .001, maximizing the cubic gives $y=0.00791814$ and physical $P_{\rm th}=13.37804\sqrt{m_{\rm phys}/\ell}$ if these coefficients are held constant. Both charged legs must remain ultrarelativistic and $\ell P\ll1$. This proxy omits running between legs, higher orders, spin amplitudes, soft effects and background losses. It supplies neither a rate nor an observational exclusion. The earlier Wilson sky bound cannot be transferred to this field.
