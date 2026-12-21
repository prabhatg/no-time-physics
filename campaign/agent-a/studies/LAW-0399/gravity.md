# Which scalar coefficient survives?

**The strict model makes a prediction. General entanglement equilibrium leaves a choice of gravitational source.** The distinction is experimentally meaningful even in the massless limit. In [0398](../LAW-0398/ball.md) two actions with different $\xi_g$ agreed on every ordinary flat-state reading. Add one new requirement. Use the same source for the Einstein response and for the completed first-law balance, with the proper spatial volume fixed by geometry alone. In that restricted massless model one previously free improvement coefficient is determined.

## Four assumptions to test separately

1. Supply a 3+1 flat massless scalar vacuum and the ball algebra with its surface completion. Evolution uses the unweighted canonical Hamiltonian, up to a vanishing total divergence. Its correlations give $\xi_m=1/6$ for the completed modular expansion. Equal integrated energies alone will never implement this test.
2. Vary the metric independently through the lapse. Define $T_g$ by variation of $(M^2-\xi_g\phi^2)\mathcal R/2$ and the ordinary scalar action. Keep the corresponding Wald term in generalized entropy. The test is a consistency test with this Einstein source. Calling the modular generator the source by definition would bypass the measurement.
3. Impose first-order entropy stationarity at fixed **proper three-volume**, with the 0175 linear area identity, a fixed vacuum reference, no other varying scalar or boundary term, and the same renormalized operators on both sides. The 0175 fixed-four-volume result is different. Project away additive constants by taking variations.
4. Allow variations with nonzero $U=\delta\int_B\langle\phi^2\rangle$. For several species require independent probes, or full column rank of their response matrix. Equality for the sum of stresses alone does not imply equality for each summand.

[Detailed derivation and countermodels](audit-gravity.md) · [Lean](Work.lean) · [Z3 checks](counts.log)

The resulting difference in generalized entropy divided by 2π after imposing the metric equation and volume constraint is $3(\xi_m-\xi_g)U/R$. It is observable with a small probability of a finite-energy coherent displacement constant inside a ball and collar. A varying probability, unlike a varying amplitude at zero, gives a nonzero linear response. At fixed geometric volume this variation tests a matter entropy against a Wald response even with zero local energy in the ball.

**A falsifier at all radii.** A minimal scalar and a constrained volume $V_3+\int_B\langle{:}\phi^2{:}\rangle/(4M^2)$ cancel the difference on every ball at first order. This rival assigns a material response to the volume standard. A purely geometric independent ruler could reject it. An extra scalar in the entropy balance can also compensate the residual. These are constructed alternatives. The nonconformal terms of [Casini, Galante and Myers](https://arxiv.org/abs/1601.00528) motivate testing such freedom but do not derive the compensator used here. With two identical response columns even the strict model admits $\xi_1=0,\ \xi_2=1/3$. Independent preparations break this degeneracy.

## Massive scalar · direct test

[mass.py](mass.py) reuses the radial quadratic forms in [0398](../LAW-0398/ball.md). A free field of mass m on a cut of n sites has $R=n+1/2$ and $\mu=mR$ fixed. Add $m^2 I$ to the unweighted radial stiffness and $m^2 F$ to the trial field matrix V, with $F_{ii}=f(i)$ and $f(r)=(R^2-r^2)/(2R)$. Form the restricted X and P from the uncut inverse square root and square root divided by two. Form the Gibbs candidate $K=\pi(p^TFp+q^TVq)$ with diagonal improvement $(6\xi-1)/R$. Use the same surface completion and degeneracy $2\ell+1$ as before. The free fit adds one coefficient with rate 2π held fixed.

Compute $D=\langle K\rangle+\ln Z-S$, using the symplectic spectrum for S and squared frequencies from $F^{1/2}VF^{1/2}$. The unique root of $6\pi\,\mathrm{tr}(X-X_{\rm trial})/R=0$ follows from strict positivity of the thermal covariance. Root bracket [.06,.4]. Every reported point checks the residual, positive curvature and gain over 1/6. Relative entropy is a population loss. A regular BIC sensitivity benchmark at k independent copies would require $k\Delta D>\ln(k)/2$ to pay for the added coefficient. These are no experimental odds.

|mR|s wave, M=8n|s wave, remote wall|through ℓ=16|through ℓ=64|Remote s-wave minimum D|Remote gain over 1/6|
|---:|---:|---:|---:|---:|---:|---:|
|0|.167961|.166667|.166524|.160357|<10⁻⁸|<10⁻⁸|
|.1|.168621|.167834|.166645|.160422|.00000376|.00001367|
|.3|.172856|.172739|.167430|.160843|.00008656|.00034747|
|1|.191937|.191937|.171120|.162646|.00095788|.00408775|

All rows have n=64. Angular columns use M=8n. [Full scan](mass.log) includes n=8,16,32,64 and the remote s wave through 128. Each finite-wall s-wave shift exceeds .0001 relative to its own massless control, and the remote shifts have the same sign. The remote calculation uses the odd image of the periodic covariance $g_{|i-j|}-g_{i+j}$, with g obtained by a cosine transform of $1/(2\sqrt{m^2+4\sin^2(k/2)})$. Check against the dense diagonalization at matched M before increasing M from 32,767 to 65,535. Fitted coefficients agree within 10⁻⁹ on that doubling. At zero mass use the exact half-line sine transform. Apparent negative zero gains are roundoff. The difference between the two angular cutoffs at mR=1 greatly exceeds the numerical precision.

### A stronger test than the fitted numbers

The [interior stationarity calculation](audit-gravity.md) requires, for **each** separation s,

$$
 \xi(s)=\frac16+\frac{ms}{12}\frac{K_0(ms)}{K_1(ms)}.
$$

At mR=1 the two interior separations R/2 and R demand .18991981 and .22495699. Arb at 150 bits encloses both, including the smaller mass tests. For any m>0 positivity of the Bessel functions and the short-distance limit exclude a constant exact fit. This proves failure of the stated local modular ansatz. It does **not** imply that a massive scalar's physical curvature coupling must drift with the size of an observer's ball. A short-distance condition at a specified matching scale is still possible. Taking the ultraviolet fixed point of the free model does not itself fix the independent curvature operator of an interacting Higgs field.

## Consequences for a common law

The [Weyl and Maxwell tests](gauge.md) independently find the low-channel geometric normalization, while changing the boundary trace leaves the bulk modular action invariant. The [lapse design](lab.md) measures a genuine control response with a separately calibrated reference. A gradient-dependent pinning term remains degenerate with the improvement. An independent measurement of that term and an independent volume definition are the missing transfer tests. The [Higgs running](../LAW-0174/cut/higgs/README.md) preserves an imposed 1/6 at one loop, without selecting it. Neither an all-order Standard Model fixed point nor a universal two-loop displacement was established.
