# Which closed paths can an ordered pulse test distinguish?

[Independent numerical checks](graph.py) · [Output](graph.log)

**Scope.** The lead supplied a diagonal free Hamiltonian, one Hermitian drive and a conjugate rival. This independent analysis challenges the use of static information to infer the order of a return. It concerns an isolated finite system and a clocked intervention. Its pulse order bounds are separate from the open three-port experiment. All numerical examples are synthetic. Every probability counts a successful projection per preparation. Conditioning on successful returns alone would discard the observable.

Let $H=\operatorname{diag}(E_i)$ have distinct real levels, set $\hbar=1$, and compare $H+u(t)X$ with $H+u(t)\bar X$ for real u and Hermitian X. Only diagonal preparations and final population measurements are allowed. These rivals match every spectrum with any constant bias u, site weights at nondegenerate energies, and individual squared matrix elements. A reversed envelope transposes the conjugate propagator, so **every palindromic pulse gives the same return probability**, irrespective of pulse strength. If the system is reset with certainty and every other output is also identical, no test on those outputs can distinguish the processes.

For the transition graph let g be the shortest simple cycle with non-real oriented product $\prod X_{v_{j+1},v_j}$. If there is no such cycle, rephase along a spanning forest to make every edge real. This gives a diagonal change of basis between the rivals, so every allowed result agrees. Gauge phases on cycles and time asymmetry are established topics in [chiral transport](https://arxiv.org/abs/1208.4049), [graph classification](https://arxiv.org/abs/1703.02542) and [short-time walks](https://arxiv.org/abs/1905.03914). The following concerns response degree under a restricted measurement and pulse alphabet. No priority claim.

## Resolved controls. The sharp degree is g

Expand each amplitude in the drive and multiply by its conjugate. Each population term is a closed walk obtained by going out along one path and back along the other. Every walk shorter than g has real product, since repeated vertices split it into shorter cycles. The drive-independent energy phases are unchanged between rivals. All population coefficients below degree g therefore match.

For sharpness choose the lowest-energy vertex i belonging to **any** non-real g-cycle, prepare i and measure its return. Take g independently weighted short real kicks at ordered times $t_1,\ldots,t_g$. Inspect the coefficient of the product of all kick areas. A split between forward and conjugate amplitudes yields two shorter closed walks at i and cancels in the difference. Only one-sided paths remain. A particular non-real cycle contributes a Fourier tag with coordinates $\omega_j=E_{v_j}-E_{v_{j-1}}$. Its coefficient on the forward amplitude difference is $(-i)^g 2i\,\mathrm{Im}\prod X_{v_j,v_{j-1}}$. The starting energy and ordered increments specify the path uniquely even for repeated gaps. The opposite tag on another forward path could cancel it through the conjugate amplitude, but its first step would have to drop below i, impossible for any contributing g-cycle. Thus the real mixed derivative is nonzero for some ordered times in **every open window** by analyticity. Continuity also permits short finite pulses.

A finite open band of control frequencies on a fixed finite observation interval does not by itself change exact existence if arbitrary coherent combinations and independent gating are allowed. Such restricted sines and cosines span a dense real subspace in square norm. An orthogonal function extended by zero outside the interval would have entire Fourier transform vanishing on that band. The finite-order response is continuous in integral norm. This argument gives no bound on the shaping cost, gate bandwidth, conditioning or shot count. A hard finite set of waveforms can lose the signal completely.

**Reader counterexample.** Let R reflect the five levels $-2,-1,0,1,2$ about zero. Give the positive triangle $0,1,2$ a loop product i and define the negative triangle by $RXR=-X$. Since $RHR=-H$, the conjugate rival evolves by $R\bar U R$ under the very same envelope. Starting at zero, its survival and all mirror-unresolved measurements agree for every drive. The script gives .03819134 in both cases. Starting at the upper extreme gives .327351 versus .290218. A fixed launch port or unresolved populations can hide an otherwise visible shortest cycle.

## Controls restricted to whole revival periods. A sharp six-order penalty

Assume $T(E_i-E_0)\in 2\pi\mathbb Z$ and $X_{ii}=0$. Each independently chosen amplitude a must be held constant for exactly T, or repeated in whole periods. The Taylor degree now counts powers of the amplitudes. For any finite train of these periods, all population probabilities match **through degree g+5**. The bound is attained at g+6 with two periods for every g at least three.

**Proof of the bound.** Remove the irrelevant phase of the analytically continued eigenvalue $\lambda_0(a)$ in each period. Write its propagator as $I+C(a)-iS(a)$ using the cosine minus identity and sine of $T(H+aX-\lambda_0(a)I)$. In each spectral projector term, the real scalar eigenphase factor for S begins at least at degree two, and for C at four. This uses the revival and vanishing first derivatives of the eigenvalues. These scalar factors are identical for the two models. Each projector's degree k coefficient is a sum of k-edge walks with real weights. This follows by expanding the resolvent about diagonal H and taking its residue at the unperturbed eigenvalue.

In the squared amplitude, terms with an even number of S factors are unchanged upon conjugation after taking their real part. One nonidentity factor alone can only use a diagonal matrix entry, which also agrees. A sign-sensitive term therefore needs at least one S and one C or at least three S factors. This costs at least six powers **in addition** to the g walk factors required for a non-real product. This proof applies also to non-return populations. Exact revival and the zero diagonal matter. Detuning or a diagonal drive may restore lower orders.

**Sharp example.** Let $m=g-1$, $E_j=j$ for $0\le j\le m$, $T=2\pi$. Use a ring with first bond 2, successive bonds 1 and $X_{0m}=i$ for the final step back to zero. The oriented product is $2i$. Define

$$
D_j=\sum_{l\ne j}\frac{|X_{jl}|^2}{E_j-E_l},\quad
s_j=\frac{D_j-D_0}{j},\qquad
C_*=\sum_{j=0}^{m}\frac{(D_j-D_0)^2}{\prod_{l\ne j}(j-l)}.
$$

In the return probability for amplitude a then b, subtract the conjugate rival. The coefficient of $a^3 b^{g+3}$ is

$$
-4 T^3(s_1-s_m)C_* .
$$

To see this, at total degree g+6 the walk is simple and all scalar factors are at lowest cost. The a pulse supplies one edge through its S term, weighted by $T s_j$. The b pulse returns around the remaining edges in C with weight $-T^2 C_*/2$. These are divided differences obtained from the residues above. That return path contains every vertex once. The two orientations give opposite imaginary products. Multiplying by the identity on the other branch and taking twice the real part gives the stated factor. A third S on the other branch would have to be diagonal at the starting site at its lowest scalar order. That term vanishes after removal of $\lambda_0(a)$ and $\lambda_0(b)$.

Explicitly $D_0=-d=-(4+1/m)$, $D_1=3$, $D_m=e=1+1/m$, all others zero. Then $s_1>s_m$ and

$$m! C_*=(-1)^m[-d^2-m(9+6d)]+2de+e^2.$$

The bracket has greater magnitude than the positive remainder for every $m\ge2$, proving sharpness. An initial uncentered calculation missed the conjugate reference phase and wrongly gave $-40.5$ for the triangle coefficient divided by $T^3$. Direct evaluation gave **688.5**. Centering the D terms as shown resolves the discrepancy.

## Verification and meaning

The script independently computes the mixed derivative by ordered density-matrix commutators for rings of sizes 3 through 9. Two complex Cauchy grids evaluate the exact two-pulse propagator with a holomorphic extension of the bra. They check all lower coefficients and the selected sharp coefficient for g from 3 to 6 to absolute tolerance .002 after division by $T^3$. These finite checks do not establish the all-g result by themselves. The exact triangle return at amplitudes .1 and .2 is .74113385 against .73937783, despite the ninth-order onset. These are not estimates from measured data. Near zero drive the number of independent trials needed can be extremely large.

The distinction is between **two dynamics relative to the same controlled pulse order**. The observer needs a preparation, a pulse generator, a phase or timing reference and a record of final successes and failures. The drive can do work. A successful return can erase the system's intermediate state while leaving evidence in the ensemble statistics. A conventional timed Hamiltonian gives all of these effects. A winding phase, a disturbance during a cycle and a fact about a unique hidden sequence are three different claims.
