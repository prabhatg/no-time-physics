# Adversarial review and local discrimination

Two independent AI reviewers worked within the same project. The mathematical reviewer received the gradient action, proposed common-cone condition and calibration. The physical reviewer received the propagation equations, gate, energy choices, readout, detour and disturbance budget. They first supplied analytical attacks independently of the evaluators and later reviewed the implementation. This is internal review. The [design](protocol.md) includes reviewer ideas obtained before scoring. It was not a blind experiment. The higher-dimensional extension, hidden parity test, additional instruments and moved probe are exploratory.

## Matching records without matching dynamics

**Separate fields.** Use two independent scalar square-root actions each with κ=2. Send F₁ and G in one, F₂ in the other. Every single-species calibration survives, but only F₁ delays G, by one. G now always wins. The rule scores half. At gaps 1 and 2 the faster F₂ can overlap the outgoing F₁ tail, requiring distinguishable channels for the F₂ receipt. This rival breaks the assumed full internal symmetry. The [mixed correction](selection.md) preserves that symmetry while violating the common-cone principle.

**Delay hardware.** A delay circuit after the taps can reproduce every terminal arrival in a free guide. The internal reference detects this in half of the trials. A more capable local controller can set the G delay before the tap as well. Even if the choice is learned only at the low-packet cutoff, that occurs by $1/4+4+3+2=9.25$ at x=32. A signal traveling four units to x=28 reaches it by 13.25. The unimpeded G front reaches 28 no earlier than 28. This leaves at least 14.75 for adaptation. The geometric fold permits shortcuts too. [Causal bounds](tracking.csv)

For an arbitrary internal station, take a rightgoing label r with target release $t=x+r+A(s)$ and $s-A(s)=2x+r-B(r)$ from the [exact solution](scattering.md). A free leftgoing side signal reaches this station at $s-x$. The slack is exactly $B(r)\ge0$. The rightgoing signal has already arrived by $A(s)$ earlier. The release derivative $(1-\kappa^2pq)/(1-\kappa p)$ is positive in these cases. Timing data alone permit an ideal causal delay device with sufficient monitoring, buffering and control information. Zero slack at a front requires ideal response. A finite programmable rival at the two measured outgoing taps has ample slack even without this idealization. Such devices need extra apparatus and energy. The argument shows non-identifiability when those channels are unbounded. It does not guarantee isolation by placing sensors farther inside.

**Late changes.** Switch after the write but before release and both forecasts reverse. Alternatively, divert the final 3/4 from a high packet into a matched dump after a common first quarter of energy. Use a closed balanced first subprofile of width 2 in both settings and a balanced remaining subprofile of width 6 on high. The leading setting and total debit are unchanged. The shorter outgoing profile then yields low-setting delays. A preprogrammed high response fails. A controller with access to the diversion still succeeds. These tests deliberately change the forecast premises.

**Correlated preparation.** Let d=1 indicate F is detoured. Give F and G extra response delays $3x/4,3y/4$ for binary x,y. Use a common hidden preparation with uniform quadruples (H,d,x,y) of fixed parity. All triple marginals, all pair marginals, and even the marginal hardware-delay distributions conditioned separately on the tag or detour agree. An error occurs exactly when $H=d,\ x=H,\ y=1-H$. Even parity forbids it. Odd parity gives probability 1/4. No ties occur. The [exact history test](score.py) compares every three-variable marginal and the [Lean proof](Signals.lean) checks the Boolean criterion. These delays exceed the guard. Measuring all four bits on actual launches would discriminate the rivals if that interrogation is representative.

## A stress measurement with no scheduled sample

Take $\tau=\rho-T$, the longitudinal difference. Free massless waves give zero even with arbitrary delays outside an otherwise empty observation region. On equal-flux overlap the determinant model gives 2/15. A local integral can reject a pure timing imitation. Define s-local label y within Fᵢ and r-local label z in G. For F₁ set i=0 and for F₂ set i=1. Inside an overlap,

$$z=y+\frac43[d_F-d_G-2(x-16)+(3+g)i].$$

Intersect the F support $0\le y\le w_i$ with $0\le z\le9$. If this intersection has length ℓ, its duration at fixed x is $5\ell/4$ and its integrated difference is $\ell/6$. This is a prediction from the wave law. No duration value goes into the decision. [Exact clipping](guide.py) and inversion of the two arrival maps agree.

**Failure at x=16.** The leading overlap is always present and distinguishes the free guide. But at gap 3 the full integral can be 5/6 for both high and low, or 7/9 for both under the other detour. Even exact readings need not identify the last packet.

**Exploratory repair at x=18.** F₁ no longer overlaps G there. The F₂ offset is $4(g-1)/3+4(d_F-d_G)/3$. Across the entire finite region $|x-18|\le1/16$ it lies between −1/2 and 19/6. Thus

$$\int \tau\,dt\ \in\ [1/4,1/3]\ \text{on low},\qquad
\int \tau\,dt\ \in\ [35/36,4/3]\ \text{on high}.$$

A normalized positive spatial average preserves both bounds. A threshold 2/3 separates them even with absolute integral error 1/4. This budget is distinct from the timing error. At the exact point the observed model ranges narrow further. See [stations](stations.csv) and [exits](exits.csv). The moved probe was chosen after inspecting the geometry. It requires independent validation.

**Pointer model.** In normalized classical units use separate local canonical pointer coordinates Q(x), Π(x), a flat free pointer Hamiltonian and interaction density $\lambda f(x)\sin\Pi(x)\,\tau(x)$ with f nonnegative, normalized over the region. Here τ is evaluated as a function of the unperturbed field's canonical data. On the stated positive-coupling branch $0\le\tau\le\rho$ since $p+q\ge2\sqrt{pq}\ge2\kappa pq$. Take $|\lambda|\|f\|_\infty<1$ so the total Hamiltonian is bounded below. With Q=Π=0 initially, Π remains zero, the field feels no force from this coupling, and $\dot Q=\lambda f\tau$. The result holds on this ideal prepared slice. A nonzero Π introduces backreaction. Collect the local records causally after a marker trailing the final packets, with no inference of completion from silence. An absent marker leaves the integral unread. Normalizing by λ requires calibrated gain, and subsequent storage and reading cost resources. A quantum pointer cannot have both canonical variables sharp. No error bound on a real quantum sensor is supplied.

A larger rival can carry trace locally. For example a free flux-balanced sector with energy density and pressure 1/5 plus stationary pressureless material with energy density 2/15 matches the instantaneous local pair. Matching all changes would require controlling where that material energy comes from and measuring its supports. This is a pointwise witness, not a full dynamic clone.

## Disposition

| Challenge | Status |
|---|---|
| No simple-wave steepening might fix every coupling | Rejected by the mixed invariant correction |
| One repeated speed root suffices | Insufficient. The proof assumes a full polarization kernel |
| Guide data might select a bulk action | Rejected by the fourth-rank and gauge counterterms. A stronger all-background scalar theorem survives |
| Additive delays prove a shared action | Rejected. Independent sectors and programmed timing can agree on calibration |
| Untimed prediction requires an external sample gate | Conditional success for a local event latch. Fork, input tag, matched readout and completion resources remain |
| Changing the detector or its hidden correlations has no effect | Rejected by the fractional detectors and four-way parity challenge |
| The pressure integral always identifies the bit at the center | Rejected at x=16. Conditional separation at x=18 |
| Timing and one pressure record certify the theory of nature | Open. Material stress, uncontrolled couplings and untested gradients survive |

The strongest next discriminator is an independently calibrated perturbation involving longitudinal gauge flux and several matter gradients, with complete local energy accounting and a bound on how that information can reach the rival sensors.
