# Does a light field survive even the electron threshold?

**REFUTED within a defined class.** Take a single scalar, conventional local gravity, an unpaired electron below broken supersymmetry, fixed pole mass, nonzero electromagnetic response and no compensating derivative in the matching potential in the prescription below. Even after adjusting the vacuum *value*, the inherited charged rolling solution fails. **UNRESOLVED** Whether UV matching cancels those derivatives. This calculation is a sensitivity test of the required cancellation. Neither its magnitude nor its sign is an observable lower bound on the full potential.

## A finite threshold in place of a quartic cutoff

**CONDITIONAL inputs.** Use zero-temperature perturbative QED in flat space at a slowly varying scalar background, below charged superpartners and heavier thresholds. Work at fixed subtraction scale Q, in dimensional regularization and modified minimal subtraction for the vacuum coefficient, with one unit-charge Dirac species and a photon. Compare backgrounds keeping the electron pole mass M fixed. Use rounded $M=511000$ eV, $\alpha=1/137$, $\rho=2.5\times10^{-11}$ eV⁴, $\Omega=0.7$, $H=7\times10^{-11}$ per year and $d_e=\partial_\chi\ln\alpha=1.6\times10^{-5}$ where $\chi=\phi/(\sqrt{2}\bar M_{\rm Pl})$. These are audit benchmarks. The inherited central drift A is consistent with zero.

**VERIFIED perturbative algebra.** Let $P=16\pi^2$, $e^2=4\pi\alpha$, L = ln(m²/Q²) with running mass m. At two loops only one photon exchanged across a closed fermion loop contributes. The separate one-current tadpoles vanish by charge conjugation. The massive exchange result follows from [Martin, Eqs. 4.35–36](https://arxiv.org/pdf/1508.00912) by taking the single Dirac trace multiplicity and quadratic charge each to be one. There is no non-Abelian vertex in this term.

$$
 V_1=-\frac{m^4}{P}(L-3/2),\qquad
 V_2=\frac{e^2m^4}{P^2}(6L^2-16L+18).
$$

**VERIFIED cross-check.** Put $D=4-2\varepsilon$, $A_p=p^2+m^2$, $C=(p-q)^2$, $T=\int_p 1/A_p$ and $J=\int_{p,q}1/(A_p A_q C)$ in Euclidean signature. Integrate the divergence of $(p-q)/(A_p A_q C)$ with respect to p. Dropping scaleless integrals gives $(D-3)J=-T\,\partial_{m^2}T$. The trace in Feynman gauge yields
$$
e^2[(D-2)T^2-4m^2J]
=e^2\frac{(D-1)(D-2)}{D-3}T^2 .
$$
Write $T=-m^2(1/\varepsilon+1-L+B\varepsilon+\cdots)/P$. The mass counterterm $-3me^2/(P\varepsilon)$ times $-4mT$ removes the B dependence. Subtract the residual vacuum poles $-6/\varepsilon^2+2/\varepsilon$ in units $e^2 m^4/P^2$. [Exact Laurent expansion](matching.py) recovers the polynomial above.

**VERIFIED fixed physical mass correction.** Use $m=M[1-(4-3L)e^2/P]$ to this order, with L now ln(M²/Q²). The finite conversion at Q=M follows from [the pole mass relation, Eq. 5.18](https://arxiv.org/pdf/2105.03974) and the logarithm from the anomalous dimension directly below it. Expanding $V_1$ subtracts $4(1-L)(4-3L)$ from the polynomial. Hence
$$
V_{\rm electron}= -\frac{M^4}{P}(L-3/2)
+\frac{e^2 M^4}{P^2}(2+12L-6L^2)+O(e^4).
$$
Replacing the running fine structure constant by its low-energy value affects higher orders. At Q=M the coefficient is **2**, versus 18 for a fixed running mass. The leading dependence is $K=\alpha M^4/(32\pi^3)$. In this prescription $K\simeq5.0161\times10^{17}$ eV⁴ and $R=K/\rho\simeq2.0064\times10^{28}$.

**VERIFIED counterexample to an absolute bound.** At $L=1\pm2/\sqrt{3}$ the finite order-$e^2$ coefficient vanishes. Its derivative squared in L is 192. Running of the vacuum coefficient restores the full answer when Q changes. A finite local potential $-K(\chi)$ cancels this term at Q=M for *all* χ, preserving the optical response. A matching law can do this but a fitted constant alone cannot. The full vacuum coefficient, its scale dependence and other thresholds must accompany any purported prediction. There is no scheme-independent probability of tuning.

## What the benchmark requires

**CONDITIONAL results.** [Rational enclosures](matching.log) use alternating arctangent series for π. Normalizing the potential to ρ at the reference point gives

| Test with other derivatives absent | Value |
|---|---:|
| $V_{,\chi}=Kd_e$ | +8.026 × 10¹² eV⁴ |
| $V_{,\chi}/\rho$ | +3.210 × 10²³ |
| $\epsilon_V=(V_{,\chi}/(2V))^2$ | 2.576 × 10⁴⁶ |
| $m_\phi^2/H^2$ for linear inverse α | 1.079 × 10¹⁹ |
| Maximum absolute electromagnetic slope for $\epsilon_V\le1$ | 9.97 × 10⁻²⁹ |
| Maximum absolute log α drift for a local one-density-per-Hubble-time budget | 3.49 × 10⁻³⁹ per year |

**CONDITIONAL interpretation.** A linear inverse gauge coupling gives $K(\chi)=K(0)/(1-d_e\chi)$ near zero. Thus $m_\phi^2/H^2=3\Omega R d_e^2$ for this component, using $3\bar M_{\rm Pl}^2 H^2\Omega=\rho$ as the background normalization. Resetting the first derivative does not remove this curvature. A nonlinear kinetic function could change the curvature. The LAW-0163 hidden slope $-[4\pi/(9\alpha)]d_e\rho$ is opposite in sign and smaller by a factor about $1.05\times10^{26}$. The ordinary potential slow-roll test assumes no tuned balancing matter force. Slow roll is not necessary for a brief passage through a turning point.

**VERIFIED local relation in this model.** The electron term alone obeys $\dot K/(\rho H)=R A/H$ where $A=d\ln\alpha/dt$. This removes dependence on the unknown speed. The inherited illustrative central $A=(136/139)\times10^{-18}$ per year gives $2.80\times10^{20}$, incompatible with a slowly evolving total energy unless derivatives compensate. With $x=d_e\Delta\chi=A/H$ used as a *hypothetical displacement*, subtracting the Taylor terms through degree n leaves $R x^{n+1}/(1-x)$ in density units. For n=0,1,2,3 these are about $2.80\times10^{20},3.92\times10^{12},5.48\times10^4,7.66\times10^{-4}$. This is an energy test over a specified excursion, weaker than preserving the entire slow-roll trajectory. There is no evidence for that excursion.

**CONDITIONAL loophole.** Allowing the physical electron mass to vary introduces a one-loop slope $4M^4 d_l/P$ at Q=M. The electron contribution alone cancels at leading order for $d_l/d_e=-\alpha/(8\pi)\simeq-2.90\times10^{-4}$ if $d_l$ is itself of order α times $d_e$. This changes both the clock and free-fall transfer. Higher orders and other species remain. A cancellation of strong running does not impose this separate relation.

## Adversarial physical tests

- **CONDITIONAL** [Banks, Dine and Douglas](https://arxiv.org/pdf/hep-ph/0112059) argue that varying couplings destabilize vacuum energy and many field derivatives. The heuristic $d_e\Lambda^4/(16\pi^2\rho)$ at 1 TeV is $4.05\times10^{51}$. It is regulator and spectrum dependent. The finite electron calculation above uses neither this cutoff nor an assumed TeV splitting.
- **CONDITIONAL** [Dvali and Zaldarriaga](https://arxiv.org/abs/hep-ph/0108217) connect a varying α to composition-dependent forces through nucleon electromagnetic energy. Keeping the QCD scale fixed leaves this coupling. A heavy or screened field changes the long-range transfer and invalidates the simple unscreened consistency relation.
- **REFUTED in the charged model** A continuous shift broken only in a hidden condensate cannot coexist with an independent visible linear scalar coupling to $F_{\mu\nu}F^{\mu\nu}$. Its variation is not a boundary term. A pseudoscalar coupled to $F\widetilde F$ can preserve a perturbative shift but need not move α. A hidden spurion transmitted into α also enters electron loops.
- **REFUTED below split multiplets** Perturbative holomorphic superpotential protection by itself does not protect the real vacuum functional in nonsupersymmetric QED. Exact unbroken supersymmetry with degenerate partners changes the calculation. Heavy selectrons and photinos affect matching but are absent in the electron EFT. Any compensating UV relation must be exhibited.
- **REFUTED for simple isolation** Removing direct hidden-visible contact terms does not remove a measured visible gauge response. Even subtracting a spacetime-constant average from the Einstein equation leaves the local scalar equation with a term $K_{,\chi}$. [Vacuum sequestering](https://arxiv.org/abs/1309.6562) motivates distinguishing these equations. **UNRESOLVED** A modified theory that also enforces cancellation in the local field equation.
- **CONDITIONAL replacement** A stabilized charged scalar plus an effectively neutral slowly evolving field, or an axion with an approximate shift and no leading α drift, evades this specific test. Neither inherits the claimed charged clock signal.

**VERIFIED replay scope.** The independent reviewer used the prior benchmark, local forecasts, the analytic diagram and a separate published polynomial check. Four Z3 queries cover the failed slope test, null, free first derivative and surviving curvature. Run bash replay.sh with Python, SymPy 1.14.0 and z3-solver 4.15.4. The underlying loop integrals and EFT assumptions are analytical inputs. No full compactification spectrum or total potential is certified here.
