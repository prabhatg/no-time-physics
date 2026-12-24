# A single cubic action and the distinction between its two gauge tests

The starting point is the discrete Fierz–Pauli action of [LAW-0461](../LAW-0461/model.md) and the Wilson three-gluon momentum factor ([Capitani, Eq. 5.25](https://arxiv.org/pdf/hep-lat/0211036)). We test whether doubling that factor supplies a self-source, including the angular momentum that the [0463 packet](../LAW-0463/packet.md) needed. This choice is inspired by gauge-theory double copies. Squaring a single off-shell vertex has no general guarantee of giving a gravitational action.

## Put the two indices on the same grid

Use incoming covectors $p=(-\omega,\mathbf p)$, $\eta=(-,+,+,+)$, $a_\mu=(\tau,a,a,a)$, $c=1$. In examples $a=1,\ \tau=1/2$. Define

$$
 P_\mu(p)=2\sin(a_\mu p_\mu/2)/a_\mu,\quad
 C_\mu(p)=\cos(a_\mu p_\mu/2),\quad
 s_\mu(p)=P_\mu(p)C_\mu(p).
$$

No sums in these definitions. Time and space have the same incidence calculus with different scales. Put component $h^{ab}$ on the half offsets of the indices occurring an odd number of times. All sums below use $p+q+k=0$ on unwrapped phases. Reciprocal shifts require the associated signs of the offset fields.

For all fields varied independently, use the trial action

$$
 I=-\tfrac12 h\mathcal K h-\tfrac12\phi(P^2+m^2)\phi
 +\tfrac{g}{3!}\sum h^{ad}(p)h^{be}(q)h^{cf}(k)\frac{V_{abc}V_{def}}4
 +\tfrac{g}{2}\sum\phi(p)\phi(q)h^{ab}(k)r_a r_b ,
$$

$$
 r=P(p-q)/2,\qquad
 V_{abc}=\eta_{ab}P_c(p-q)C_a(k)
 +\eta_{bc}P_a(q-k)C_b(p)
 +\eta_{ca}P_b(k-p)C_c(q).
$$

The cosine indices in V label components without extra summation. Momentum sums include the conservation delta and the quadratic terms pair opposite momenta. Real fields obey Fourier reality. Overall common coupling g is chosen by the Newton normalization. The scalar is a matter probe. With $P=P(p)$, $W_b=P^a h_{ab}$ and $H=\eta^{ab}h_{ab}$ the free kernel is

$$
 (\mathcal K h)_{ab}=P^2 h_{ab}-P_aW_b-P_bW_a+P_aP_b H+
 \eta_{ab}(P^cW_c-P^2 H).
$$

The free gauge directions $P_a\xi_b+P_b\xi_a$ lie in its kernel for arbitrary momentum. There are two transverse traceless (TT) polarizations at nonzero null P after gauge reduction. This is a supplied spin-2 field. The scalar matter vertex is [0461's free stress](../LAW-0461/mobility.md), now part of an action. Both couplings enter the same field variation. Products of sines and cosines are finite translation stencils. Exchanging two legs negates V and leaves the square unchanged. Shifting p by a reciprocal unit along i and k by its negative multiplies V by $(-1)^{[a=i]+[c=i]}$. Squaring gives exactly the requisite offset parities for the two tensor legs. A direct unaveraged continuum commutator would miss these signs.

## What works on physical inputs

Abbreviate $P=P(p), Q=P(q), K=P(k)$. Contraction gives

$$
 K^c V_{abc}=\eta_{ab} C_a(k)(Q^2-P^2)
 -P_a K_b C_b(p)+Q_b K_a C_a(q).
$$

Indeed $K\cdot P(p-q)=Q^2-P^2$, $P(q-k)=-2K C(q)-P$, $P(k-p)=2K C(p)+Q$ componentwise. The $K_aK_b$ terms cancel. Both free physical inputs are transverse on each index with $P^2=Q^2=0$. Thus the quadratic tensor source

$$
 T_{cf}(p,q)=\tfrac14 V_{abc}V_{def}h_1^{ad}h_2^{be}
$$

is conserved at any output momentum. The scalar source passes by the equal-mass identity $K\cdot r=0$. A common symmetric T supplies $T^{00}$ for energy, $T^{0i}=T^{i0}$ for transport and momentum density, and $T^{ij}$ for the flux of momentum. The time-space entries sit on the shared half offsets. Summing the incidence divergence over a patch cancels identical entries on internal faces. This is an exact compatibility test for the quadratic source of free waves. It makes no claim of an exact conserved stress for the fully interacting map.

At $q=-p$ the last two cyclic terms in each V vanish on physical inputs. Hence $T^{\mu\nu}=s^\mu s^\nu(h_1:h_2)$ and $T^{0i}/T^{00}=s_i/s^0=\partial\omega/\partial p_i$. For equal spatially opposite, same-frequency waves the time row vanishes by conservation when $K_0\ne0$. For conjugate waves the energy agrees with the positive free step invariant under the same plane-wave normalization as 0461. More explicitly, per component $u=Ae^{-i\omega n\tau}+{\rm c.c.}$ the spatially integrated constant part of $(u_n^2-u_{n+1}u_{n-1})/(2\tau^2)$ is $2|A|^2\sin^2(\omega\tau)/\tau^2$. The action source and mechanical charge therefore agree after factoring out the common coupling and mode volume. Local energy densities admit improvements.

### The alternating pair

Use unit-polarization plus waves along x with $p_x=\pi/3,\ q_x=2\pi/3$ and the same positive frequency sign. Their sum is at the spatial Nyquist point. For output phase $p+q$, $P_0=-2.578438802$, $P_x=2$, and

|Density|Momentum and energy current|x stress|
|---:|---:|---:|
|0.1504133361|0.1939157911|0.2500000000|

Both rows of the divergence vanish. An ordinary site derivative has symbol $\sin\pi=0$ and cannot carry the time-varying density. The staggered action removes exactly this problem of 0463 for the tested order. The opposite-frequency pair at $p_x=q_x=\pi/2$ instead has static density 1.75, zero pressure and zero energy current. [vertex.py](vertex.py) checks 300 seeded physical pairs, signs, all six permutations, the vector and tensor identities, and integrated currents within $10^{-11}$.

## The stronger gauge test fails

A full cubic Noether identity requires the variation of the cubic term under a linear gauge change to vanish on **every** pair of free solutions. A correction to the transformation contributes the free field equation and vanishes on those solutions. In particular, a pure gauge leg can have non-null momentum. It was excluded by the physical TT check above.

Take $k=(-2\pi/3,0,0,\pi)$, $p=q=-k/2$. Use the plus tensor $xx-yy$ for k and the pure gauges $P^\sharp\otimes e_x+e_x\otimes P^\sharp$ and $Q^\sharp\otimes e_x+e_x\otimes Q^\sharp$ on the other two legs. All three solve the free equations. Contracting V with the x vector on the third leg leaves mixed entries $-Q^2$ and $P^2$ on the other two. The y contraction vanishes. The cubic coefficient is

$$
 -P^2 Q^2/2=-(4\sqrt3-6)^2/2=-0.4307806183\ldots .
$$

The same test at $k_z=\pi/2$ gives −0.00238749. This is a gauge failure, not a physical signal. Its existence away from the corner matters. The action cannot consistently identify coordinate changes as redundant. A divergence-dependent counterterm could cancel this example without changing the three-TT result. For instance a term proportional to $h_3^{\mu\nu}(P\cdot h_1)_\mu(Q\cdot h_2)_\nu/2$ cancels this particular contraction with the displayed convention. This is not a complete repair.

A larger rival class also survives the free tests. A symmetric factor $1+\lambda\prod_{\ell=p,q,k}\sum_i a^2P_i(\ell)^2$ multiplying the squared vertex is local, preserves the TT identity and agrees in both value and first derivative at zero transfer. It changes finite-transfer amplitudes. The [collision test](collision.md) addresses why adjusting a local cubic term alone cannot rescue the stated source charges.
