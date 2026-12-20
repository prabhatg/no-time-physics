# Growth, cosmic duration and mass prescriptions

[Prior chain calculation](../LAW-0341/mass.md) · [Forecast](sky-plan.md) · [Arb calculation](growth.py) · [Log](growth.log) · [B review](https://github.com/prabhatg/no-time-physics/pull/725)

Use the notation of [the interpolation calculation](sharp.md). Masses are nominal scales for a scalar response with no decay or interactions. Adopt $\ell=1.616255\,10^{-35}/3$ m, $\hbar c=1.973269804\,10^{-16}$ GeV m, $\hbar=6.582119569\,10^{-25}$ GeV s, and $T=13.8$ billion Julian years as fixed test inputs. The age is a benchmark motivated by [Planck](https://arxiv.org/abs/1807.06209). No uncertainty on these inputs is propagated. Demand $T\max(0,\mathrm{Re}\,q)<1$ at every mass through 173 GeV, separately from zero growth. If s has a fixed complex pole, spatial momentum subtracts a real nonnegative number before taking the square root, so zero spatial momentum maximizes the growing rate.

## Expansion and its sheet

Write $F(y)=1+y(a+c\log y)+y^2(b+d\log y)+\cdots$, taking coefficients from the two entire series. Put $z=s/m^2=-1+\delta$, $\eta=m^2\ell^2$, $H=a+c(\log\eta+i\pi)$ and $I=b+d(\log\eta+i\pi)$. Continue from above via $\log z=i\pi+\log(1-\delta)$. Inserting in $z+F(\eta z)=0$ gives
$$
\delta=\eta H-\eta^2[H(H+c)+I]+O(\eta^3(1+|\log\eta|)^3).
$$
With $q/m=i\sqrt{1-\delta}$ at rest,
$$
\mathrm{Re}\,q/m=\pi c\eta/2-\pi\eta^2[3c\mathrm{Re}H/4+(c^2+d)/2]+O(\eta^3(1+|\log\eta|)^3).
$$
A positive sign places the upper continuation on the physical sheet. A negative sign describes a resonance on continuation through the cut. The original [Johnston link](https://arxiv.org/abs/0806.3083) J has $c=6j=\sqrt6/(2\pi)$, hence growth $\sqrt6\,m^3\ell^2/4$ to leading order. S has the opposite leading sign. For D the first nonzero term is $+3\eta^2/16$. When the first two log terms vanish the next log enters with sign plus in the root, giving $+3j\eta^3/8$ for Q and $-3j\eta^3/8$ for the limiting T. A zero bare mass is handled directly by $G_0$.

## Error control

For J,D,S,Q and $0<\eta\le10^{-30}$, every slit zero has $|z|\le200$ by the exterior radial bound in [sharp.md](sharp.md). On that disk the series gives $|F(\eta z)-1|\le10^7\eta(20-\log\eta)<1/4$. On $|z+1|\le1/4$ of the upper continuation the derivative in z has bound $10^6\eta(20-\log\eta)<1/2$ and the image under $-F$ stays inside. To see the constants, bound the two nth coefficients in the parentheses by $10(n+4)^3/2^n$ each using $12j<1$, the quadratic P and $|a_n|<n+4$. Use $|z\log z|\le200(6+\pi)$ on the slit disk, and $|\log z|\le4$, $|z|\le2$ on the continuation disk. The derivative adds at most a factor $n+2$ to the same coefficient bounds there. The n≥1 geometric tails cost less than the n=0 majorants. This proves the contraction and justifies the expansions. On the six mass points the omitted n≥18 tail of the map is below $10^{-300}$ by the same estimate. Twice the residual plus twice this tail encloses the error of the computed fixed point. [growth.log](growth.log) reports these final enclosures separately from the exploratory truncated grid.

For uniform control in between mass points, at real z in the smaller disk the imaginary part of the map is exactly $-\pi j\eta zQ(\eta z)/2$. Its sign persists at the fixed point, since the change vertically from its real part has modulus below half the imaginary displacement. Here Q denotes the entire function, also for the list named Q. The constant, linear or quadratic leading term determines the sign for J,S or the two controls by the same geometric bound. For D and Q the vanishing constant gives $|Q(\eta z)|<10^5\eta$ there, hence $|\mathrm{Re}\,q|/m<10^6\eta^2$ by the square root and contraction. Even this loose bound times $mT$ is below one throughout the mass band. S has an independent [global count](range.md).

|Mass input GeV|J e-folds|D e-folds|Q e-folds|
|---:|---:|---:|---:|
|.000511|4.03e−8|2.40e−54|6.08e−101|
|.105658|.356|9.08e−43|9.82e−85|
|.938272|249|5.01e−38|4.27e−78|
|80.37|1.568e8|2.31e−28|1.45e−64|
|125.1|5.913e8|2.11e−27|3.20e−63|
|173|1.564e9|1.07e−26|3.10e−62|

J crosses one e-fold near .149046 GeV. At the top proxy the second term contributes $1.61\,10^{-24}$ e-folds. Reducing the rate at this mass requires a factor exceeding $1.5637\,10^9$. The exercise assumes the same flat free law over the age interval.

## Why the other three options matter

1. [Smeared family](../LAW-0340/family.md). The existence argument for a four-dimensional $1+M-H$ controls every nonnegative shift. It passes this mean age criterion but a finite list still fails the positive diagonal test by its contact-subtracted large-s behavior. No explicit noise-safe list is selected. For a finite order, solve $(1+M)X=J+HX$ with strict H. The induced norm bound is $\|X\|\le\|J\|/(1+M-\|H\|)$ under a positive margin.
2. **Bounded contour.** For each growing simple mode replace $\theta(t)e^{qt}$ by $-\theta(-t)e^{qt}$. Both have the same delta source for the first-order factor. The new mode is bounded by one in modulus, but can precede its drive. Its envelope falls on a time of $2.785\,10^8$ s, 8.82 years, at the 173 GeV proxy. A supplied 1.4 GeV width corresponds to $4.70\,10^{-25}$ s, a ratio of $5.92\,10^{32}$ [see the PDG review](https://pdg.lbl.gov/2025/reviews/rpp2024-rev-top-quark.pdf). This comparison does not measure a precursor amplitude. The rapid phase and the physical width matter. No coupling to a real top has been specified. This is a contour diagnostic inspired by [Anselmi](https://arxiv.org/abs/1809.05037), without an interacting fakeon quantization. It gives up the strict order recursion.
3. **Positive mixing.** In [the prior block](../LAW-0341/reciprocal.md) replace the local kinetic argument by B. Eliminating the center gives $B+T_{\rm bath}-\lambda^2bb^\dagger/(B+6)$, eliminating the bath gives $B+6-\lambda^2\langle b,(B+T_{\rm bath})^{-1}b\rangle$. At zero the latter is $6M/(1+M)\ge0$. Local B=s gives a stable line at 6 in Y and a gapless continuum. With $B=k^2/\bar G_0$ in physical units every eigenvalue t of the internal K instead uses the original J chain at mass $\sqrt t/k$. Positive mixing rotates coupling vectors but each visible positive discrete mass in the tested band still grows. The hidden mass at the four k values is at least 966 GeV. The same small-argument analysis extends to $\eta<2\,10^{-20}$ there with the contraction bounds still below 1/2. A field orthogonal to an eigenspace can miss its instability.

For a finite causal block the ring telescope in [Layers.lean](Layers.lean) proves unique inversion from nilpotence. In the chain case use $A=-G_0K/k^2$ and $\|X\|\le\|J\|/(1-\|A\|)$ if $\|A\|<1$. These are sufficient finite estimates only. The three-event Z3 witness has adjacent amplitudes 3 and direct −4, giving $-4-9m^2$ after feedback in rescaled units. A causal finite solution can have arbitrarily large gain. The two-sided mode requires future boundary data even on a finite sample. None of these identities proves stability of an infinite interacting quantum system.
