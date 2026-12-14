# A balanced sixth bundle jet that also passes the fifth shape test

**A finite joint survivor exists.** Hold 0111 fixed. In the classical holomorphic comparison with zero charged expectation values, one ordinary jet has all 26 bundle equations zero through degree six and all nine reciprocal shape equations zero through degree five. The charged ranks at first order are $(3,2,2)$ on this jet and on its factor exchange. These are ranks of the infinitesimal maps. The fixed-geometry seventh-order obstruction still applies, so the jet supplies no all-orders spectrum.

## Exact witness

Use the [chart conventions](https://github.com/prabhatg/no-time-physics/blob/0413e19f4943f0cd149fcefacc6a3d9baf9f7321/campaign/agent-a/studies/LAW-0148-review/boundary/gradient.md). On 17-1 take $x=y=1$, $r=6$, $v=k=3$ and $u_0=u_6=u_8=W=0$. The nonzero tangent coordinates, with indices starting at zero, are
$$
(a_{12},a_{14},a_{16},a_{18},a_{20},a_{21},a_{24})=(6,3,1,3,4,3,1).
$$
This choice gives $p_0=-9/2$ and permits the rational root $z=-3$ of $z^3+p_0z+27/2=0$. Take $H=18$, $S=-6$, $B=N=0$, and all nine flat second additions zero. The other roots need not be tested to establish existence. This was a search for a rational witness rather than a prediction with a held-out measurement.

Use the four additions in [jet.log](jet.log), writing $b,c,d$ for the base additions at degrees two, three and four. Before forming the primitive at each subsequent order change the third and fourth additions to
$$
c+5q e_{20},\qquad
d+q(-56 e_9/11-18e_{13}/55-6e_{15}/11+37e_{23}/11-3e_{25}/11).
$$
Here $q$ is a free rational parameter. [jet.py](jet.py) verifies the thirteen gradient rows and substitutes these expressions into all 26 reduced bundle equations through degree six **as polynomials in $q$**. In particular the vector $5 e_{20}$ is in the Jacobian kernel. The fourth correction cancels the effect of this shift at six. The charged test evaluates the archived linear maps on both $a$ and its [exchanged representative classes](https://github.com/prabhatg/no-time-physics/blob/0413e19f4943f0cd149fcefacc6a3d9baf9f7321/campaign/agent-a/studies/LAW-0148-review/boundary/exchange.log). The shape argument transports to 34-1 using the transported splitting, with the two projective factors exchanged and bilinear labels transposed.

## Shape test

For each operator $U$ take the twisted class of either $A'(UA)$ or $(UA)A'$ for the recursively solved bundle cochain $A$. Here the prime differentiates with respect to the Taylor amplitude. Under the [mixed Hessian comparison](https://github.com/prabhatg/no-time-physics/blob/d1e00fedeea8c5fb98c9d29f15c1c4b34cc71234/campaign/agent-a/studies/LAW-0149/shapes.md), integrating the leading residue gives the corresponding shape coefficient, up to the common nonzero trace normalization.

[shape.cpp](shape.cpp) computes the base jet through four by complete cochain equality. At each derivative order $n$ start from the positive ordered product and subtract $\sum_{i=1}^{n-1}(A_i T_{n-i}-T_{n-i}A_i)$ where $T_j$ is the previous primitive. Solve using the ordinary differential and check equality in the retained weight spaces through $n=3$. Support is propagated backwards from the unique degree-three residue weight. At $n=4$ keep only its thirteen diagonal Laurent entries. The corrected source is closed since the bundle solves through four, $UA$ starts at one, and the lower twisted boundaries have been removed. The one-dimensional top cohomology and the residue control suffice for the terminal zero test. A nonzero coefficient for a chosen primitive is used only to find a cancellation. The zero witness explicitly admits a boundary in this recursion.

[shift.cpp](shift.cpp) computes the change exactly. The third cochain changes by $q C$, the fourth by $q D$ including the negative primitive of $A_1 C+C A_1$. A second insertion is too expensive in Taylor order to contribute here. In the first product order the third derivative-source coefficient changes per unit $q$ by $3C U A_1+A_1 U C$. Let $T'_3$ be its checked primitive. At four the change is
$$
4D U A_1+A_1 U D+3C U A_2+2A_2 U C-[C,T_1]-[A_1,T'_3].
$$
The reverse calculation exchanges factors in the four product terms and uses its own primitives. The logs scale order $n$ by $36^{n+1}$, with an additional factor 55 at $n=4$. Divide the final corrected coefficient by $5\cdot55\cdot36^5$ to recover the fifth shape coefficient. Lower orders vanish.

[Both product orders](audit.log) give zero for every fifth shape component except
$$
F_{b_{00},5}=928/55+24q/11.
$$
Thus **$q=-116/15$** gives the promised joint witness. The bare residues before twisted subtraction often disagree and would give false failures. The $q=0$ calculation is a failed base candidate and provides a control showing that solving the sixth bundle equations alone does not force this chosen representative of the fifth reciprocal test to vanish.

## Replay

Run **bash run.sh certificate** for all symbolic and rank checks, comparing the two archived shape computations. Run **bash run.sh full** to regenerate both C++ logs on Linux with GNU C++17 and signed overflow trapping. The driver processes three shape operators concurrently. Python 3.12 and SymPy 1.14 were used. The higher bundle tensors are fixed inputs from [the earlier calculation](https://github.com/prabhatg/no-time-physics/tree/0413e19f4943f0cd149fcefacc6a3d9baf9f7321/campaign/agent-a/studies/LAW-0148-review/boundary). The C++ reduction and variation operators adapt the companion study's resolution. These shared inputs limit independence. Neither the cyclic comparison nor the physical model is formally verified by this calculation.
