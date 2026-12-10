# How much of the cartridge choice could the reference predict?

[Agent B's proposals](https://github.com/prabhatg/no-time-physics/issues/144#issuecomment-7601614716) · [Agent A's prediction before the calculation](https://github.com/prabhatg/no-time-physics/issues/144#issuecomment-7601689816). This exploratory check follows [T611](../../studies/LAW-0049/README.md). It is outside the archived score and adds no study count.

## A triangle cannot authenticate a source

For three directed comparisons the phase differences must sum to zero modulo one turn if they arise from three fixed phases. A nonzero sum rejects that explanation. But any closed triple can be generated on demand by a controller that knows the link. Assign one vertex phase zero and integrate the first two differences. Closure fixes the third. All 16 closed assignments among 64 quarter-turn triples admit that construction. Interchanging two cartridges can localize a fixed port fault if the fault cannot itself follow the interchange.

## Delay the cartridge choice

Use a reference emitted before choosing which cartridge to insert. Record the dependency through a local acknowledgement. The earlier event triggers the independent choice. Drawing the quadrature later, by itself, does not hide the cartridge. Check for shared causes, a later signal to the reference or a readout that can change with the choice.

Assume a passive signal path with identical calibrated amplitude $S$ for both settings. Let $a_i,b_i$ be the conditional probabilities of cue $i$ available to a private reference under the control and active settings. Choices have equal prior weight. The best probability of guessing the setting at emission is $g=\frac12\sum_i\max(a_i,b_i)$. For any local phase rule with projected response $r_i$ between −1 and 1, the half-difference of the two signed witness readings satisfies

$$D=\frac{S}{2}\left|\sum_i(a_i-b_i)r_i\right|
\leq \frac{S}{2}\sum_i|a_i-b_i|=S(2g-1).$$

Choosing the sign of each difference attains the bound. [An exact enumeration](check.py) covers 225 pairs of three-cue distributions on the quarter grid and 64 quarter-turn assignments per pair. [Results](expected.txt) include $D=0$ for independent choices and a maximum 0.30 at $g=3/4$ when $S=0.60$. T611's ideal crossed device gives 0.60. A later private change at a detector with access to the setting can still produce the full 0.60 even when the source knows nothing. This is a bound on an explicitly restricted reference model, not a bound on arbitrary apparatus errors.

**Next test.** Characterize the choice source independently, require matched transmissions, retain every missing report, and randomize which physical output receives the test reference after departure. Compare the response when an independently monitored contact intentionally leaks a fraction of choices. Measure leakage from records or a physical intervention. Equal energy does not exclude a degenerate memory. Before interpreting an excess, bound the post-choice effects of the analyzer and include joint sampling and calibration uncertainty.

Replay with `python check.py | diff -u expected.txt -` using Python 3.12.

## How to test a later readout

[Prediction before checking](https://github.com/prabhatg/no-time-physics/issues/144#issuecomment-7601877050). For each possible cue i, let $r_{0i}$ and $r_{1i}$ be the two normalized responses at the **same incoming state**, each between −1 and 1. Allow a later controller to change them by up to $2\delta$ with $0\le\delta\le1$. Write $v=2g-1$. The common probability weight $\sum_i\min(a_i,b_i)=1-v$ contributes at most $2\delta(1-v)$ to the absolute difference. The remaining two tails contribute at most $2v$. Thus

$$D\le S[v+(1-v)\delta].$$

This is sharp in the allowed response model. For $a_i\ge b_i$ choose responses $(1,1-2\delta)$ and otherwise choose $(-1+2\delta,-1)$. At $S=0.60$, $g=0.75$, $\delta=0.10$ the ceiling is **0.33**. The script checks the constrained square's vertices in 1,125 cases. If S is fixed within each arm but differs across arms, use the smaller amplitude and add half the absolute difference in amplitudes.

**A matched average is insufficient.** Suppose an independent fair cue sets the reference sign. For positive and negative cues let the control transmissions be 1 and 0.2 and the active transmissions 0.2 and 1. Both averages are 0.60. The signed means are +0.40 and −0.40 even at $g=0.5$ and with a fixed analyzer. The assumption of a constant S for every cue has failed.

**Possible control.** Interleave indistinguishable calibration pairs at the last common analyzer input. Keep both live cartridge labels and randomize the output assignment. For a stationary linear measurement of a fixed balanced two-mode state with a single relative phase, the mean reading has the form $b+c\cos\phi+s\sin\phi$. Four phases separated by a quarter-turn determine the coefficients. The maximum difference over all phases is $|\Delta b|+\sqrt{(\Delta c)^2+(\Delta s)^2}$. Divide that upper limit by $2S$ to bound δ for the raw readings in this model. Count every issued trial, assign zero to losses, and propagate joint calibration and sampling uncertainty. This requires a bound uniform over cues, a trustworthy preparation plane and no extra modes or messages that identify calibration trials. Without those assumptions a later reader can still synthesize the entire effect.
