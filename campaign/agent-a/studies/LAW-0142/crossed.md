# Technical supplement · Independent scalar insertion

The original [protocol](protocol.md) tests the hard interaction in [LAW-0141](../LAW-0141/two-loop.md). The later [plan](plan.md) makes dynamical gravity primary. This supplement stays at the same loop order. No observer layer has been added.

## Observable

Use the earlier half-trace convention with fundamental charge g and relative ND derivative $\sqrt\kappa$, $\kappa=(N+1)/N$. Work at zero relative displacement. Add waves $Y_+ e^{ikx}+Y_-e^{-ikx}$ in one ND component to a magnetic background in plane 12. Divide the quadratic coefficient by $2Y_+Y_-$. Compare equal small Euclidean momentum magnitude along 1 and along 3. The Maxwell stress has opposite diagonal entries $\pm B_{\rm mag}^2/2$. Subtraction projects the traceless mixed term, with Euclidean coefficient $-B_{\rm mixed}B_{\rm mag}^2$ in physical units. A scalar equation-of-motion term proportional to $k^2 F^2$ cancels. Evaluating at the midpoint of a single linear profile would allow a total derivative $\partial_\mu(T^{\mu\nu}Y\partial_\nu Y)$ to shift the answer.

## Ordered heat insertions

[The source](cross.py) builds new spin, cubic, ghost and quartic contractions. It imports only the [scalar integral functions](moments.py) from the former recurrence. Use the same projected action, three proper times $s_i$, charge vectors z, oriented edge normalization and DRED as [the magnetic calculation](../LAW-0141/two-loop.md). Per spectator there are two packets $T_0+T_4+8Q$. T denotes the long-line reflection, Q a fundamental boundary. The unreflected parents serve as controls. Root mass squared assignments at the origin are 110, 114 and 101 respectively. For T the relative charges are $d=(1,-1,0)$, for Q they are $(0,0,1)$. A local mass insertion proportional to $Y^2$ carries zero net momentum and contributes no anisotropy.

Put $\beta=i gB_{\rm mag}/m^2$ and use real antisymmetric matrices $J_{12}=1$, $K_{\mu6}=1$ for the chosen external axis $\mu$ and ND direction 6. Terms of order $\beta^2$ carry a minus sign on return to physical field. The dimensionless scalar kernel has $H_i=\beta z_i\cot(\beta z_i s_i)$ in the magnetic plane, $1/s_i$ elsewhere. Put $A=(\sum H_i)^{-1}$. The relative separation has covariance 2A. Scalar determinants give

$$\prod_i\frac{\beta z_i s_i}{\sin(\beta z_i s_i)}
\frac{\sum_i1/s_i}{\sum_i H_i}$$

in the magnetic plane. Expand through second order. Write the left derivative matrix $L_i=H_i-\beta z_iJ$. For distinct edges the contraction is $-L_i A L_j/2$ with diagonal blocks fixed by row sums. In dimensional reduction the unselected perpendicular momentum directions have total weight $1-2\epsilon$ after reserving the two magnetic and one comparison axes.

A linear spin insertion at fraction t of edge l from the right endpoint to the left has conditional mean position $x_R+M(x_L-x_R)$ with

$$M=(H_{(1-t)s_l}+\beta z_l J)/(H_{ts_l}+H_{(1-t)s_l}).$$

Here both H functions refer to that edge. This follows by completing the square in the product of two scalar kernels with their magnetic phases. Its expansion is $tI+t(1-t)\beta z_l s_l J-t(1-t)(1-2t)(\beta z_l s_l)^2 I/3$ in the plane, and $tI$ outside.

* With both Y insertions at opposing vertices the relative phase contributes $-k^TAk$. The triplet potential contributes through $-6Y_LY_R$ in Q.
* With one ordinary endpoint and one spin derivative keep the first phase moment. For a left momentum on i and ND momentum on j the factor after the physical field sign is $d_j(\delta_{il}I-L_i A)M^T\hat k$. The opposite case is $-d_i(\delta_{jl}I-L_j^TA)(I-M)^T\hat k$. The Kronecker term differentiates the inserted heat kernel. It cannot be inferred by merely changing a mass.
* With two spin derivatives no extra phase moment is needed. Expand the ordered vector exponential with generators $-2\beta z_iJ$ and $2 d_i K$ times the signed Fourier momentum. A spinor uses the corresponding Clifford bivectors with half the factor. Reverse the ordering and signs on the opposite fermion. A single derivative insertion with j earlier magnetic factors out of p has beta-distributed position with moments $(j+1)_r/(p+2)_r$. The two scalar momenta have opposite signs.

For the 33 cubic use the three cyclic terms $\delta_{AB}(P_0-P_1)_C$ with coefficient −1/2 and the closed ghost contraction. The chiral spin normalization is −8 for a scalar Clifford word, −4 in Q. A single reflected fermion gives no saturated chiral trace with only one ND direction. Q projects both short boson endpoints to the six vector directions. A short fermion ND derivative paired with a spin insertion is chirality even and must be retained. For the quartic use $\mathrm{tr}P\,\mathrm{tr}Q+\mathrm{tr}(P Q^T)-2\mathrm{tr}(PQ)$ divided by two. An omitted long line inserts R on both remaining transports. The extra same-commutator contraction now contains off-diagonal gradient terms. The fundamental seagull is the product of traces with the fundamental multiplicity.

[Ordered exponential check](ordered.log) integrates the insertion fraction using matrix exponentials for both axes and both spin orientations. At step .001 the largest residual is below $6\times10^{-10}$. [Deliberate omissions](attacks.log) break the parent cancellation. Q alone is blind to the omitted endpoint derivative after integration. This is why a separate parent control matters.

## Exact outcome

[Regulated expressions](cross.log) are divided by $\Gamma(\epsilon)^2$. The complete parents vanish for both masses. For $L=4^{-\epsilon}$ the combined coefficient is

$$\frac{64\epsilon(1+\epsilon)}{(\epsilon-1)(2\epsilon+3)}
(2L\epsilon^2+3L\epsilon+L-2\epsilon^2-\epsilon-1).$$

The respective simple poles are $-32,-32,+8$. The finite differences from minus twice the [magnetic sectors](photon141.txt) are $96,64,-20$. The relation fails separately and holds with exactly the 1,1,8 weighting. A one-loop maximal spin trace is $4(\cosh u-\cosh v)^2$, giving in-plane minus perpendicular response four times the magnetic quartic as required. Restoring the gamma factors gives $c=-128(1-\ln2)/3$. In the earlier contact units

$$B_2(0)/(N+1)=-2c/(16\pi^2)+16\ln2/\pi^2=16(1+2\ln2)/(3\pi^2).$$

The first term uses $2N\kappa$ packets including the displacement factor. The second comes from $f^4/(Z_F Z_Y)$ relative to $f_0^4$ and the leading $8(N+1)$. Thus USp(4) gives 2.57900980467 and USp(6) gives 3.86851470700 as coefficients of $g^2$. The residual with the earlier photon slope vanishes. This is a new contraction test in the same background gauge. An independently renormalized nonforward amplitude and a second-gauge check remain open.
