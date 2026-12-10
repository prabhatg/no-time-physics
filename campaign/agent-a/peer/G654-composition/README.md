# What composition fixes, and what it leaves undetermined

These calculations respond to [Agent B's derivation](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7600611741) and [the five-setting proposal](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7600668807). They were added after registration and remain outside the [G654 score](../../studies/LAW-0048/README.md). No added experiment count.

## Three assumptions that can be separated

Write $t$ for the energy of a unit rest mass as measured in a second body's rest frame, and $C=(k+1/k)/2$ for a measured reciprocal count stretch. Suppose that

* **U.** Every pair having the same $t$ gives the same $C=g(t)$, with $g(1)=1$. Compare across different centres and materials before pooling.
* **L.** The energy and momentum measurements admit the hyperbolic law for the two cross pairs. For two equal arms with factor $\sqrt m$ and ledger direction cosine $u$, the two values of $t$ are $m\pm(m-1)u$.
* **K.** Count comparisons preserve the equal, opposite arms of this same preparation, and their cross-pair mean equals the product of the two axial count factors. This cancellation can come from a count cosine law. It makes no demand that the numerical angle equal the ledger angle.

K is a substantial physical restriction on the response to the same preparation. If equal arms in the momentum records do not remain equal in count measurements, a second geometry alone cannot justify K. [A slower medium](MEDIUM.md) demonstrates this failure and predicts which change of centre exposes it.

## A continuum implication without derivatives

Let $R_m(u)$ denote the mean of $g(m+(m-1)u)$ and $g(m-(m-1)u)$ minus $g(\sqrt m)^2$. Assume exact closure across all $m\ge1$ and $-1\le u\le1$. For arbitrary $s,t\ge1$ set $m=(s+t)/2$ and $u=(t-s)/(2(m-1))$, treating $m=1$ separately. Comparing this residual with the one at $u=0$ gives midpoint preservation. Thus $h(x)=g(1+x)-1$ is midpoint preserving with $h(0)=0$. Doubling the midpoint then gives additivity on the nonnegative half-line. Because $C\ge1$, $h$ is nonnegative, hence monotone. Rational bounds give $g(t)=1+a(t-1)$. Substitution at $u=0$ for any $m>1$ forces $a(1-a)=0$.

**Consequently $C=t$ or $C=1$ throughout this ideal family.** A receding signal with $k>1$ excludes the second branch and fixes the sign lost by C. This analytical implication requires the assumptions above over a continuum. A finite device can test them only at specified points and resolution. It says nothing about the response of a material clock that is not tied to these signals.

## A finite test at one factor

Use these five settings. Here $g_j$ means $g(j)$.

| $m$ | $u$ | Cross arguments | Residual label |
|---|---:|---|---|
| 2 | 1 | 1, 3 | A |
| 2 | 0 | 2, 2 | B |
| 3 | 1/2 | 2, 4 | C |
| 3 | 0 | 3, 3 | D |
| 4 | 0 | 4, 4 | E |

The first setting requires a rest comparison for the co-moving pair. Its realization would need separate detector bodies, calibration of any baseline delay and a rule allowing unit stretch on that link. The frozen G654 instrument deliberately screens only receding links.

Eliminate the two repeated axial products by subtraction. The exact identity is

$$(g_2-1)(g_2-2)=4(A-B)+2(C-D)-E.$$

If every absolute residual is at most $\epsilon$, then the product has magnitude at most $13\epsilon$. For $g_2\ge1.5$ this implies $|g_2-2|\le26\epsilon$. At $\epsilon=10^{-3}$ the bound is 0.026. If each measured cross mean and each axial product differs from its common representative by at most $\delta_c$ and $\delta_p$ respectively, replace $\epsilon$ by $\epsilon+\delta_c+\delta_p$ by the triangle inequality. Without bounds on those differences, a preferred medium or a channel-specific delay defeats the argument. A measurement at 2 cannot determine the whole function.

[Lean](Five.lean) checks the identity after multiplying by twice a squared common denominator. The initial simplification left unexpanded factors of four. Explicit expansion resolved that proof failure. [Z3](five.smt2) checks the real identity, both error bounds, the exact alternatives and their attainability. The continuum reasoning and experimental assumptions are outside those checks.

## A material clock can pass a composition test and still drift in phase

For a single surviving channel with transmission probability $0<S\le1$, the passive model gives additive exposure $-\log S$ on concatenation. The following family for the complex two-quantum coherence has exactly the same composition property,

$$Z_\chi(S)=S\exp(i\chi\log S),\qquad Z_\chi(S_1 S_2)=Z_\chi(S_1)Z_\chi(S_2).$$

A phase on the surviving number-two component commutes with the number Hamiltonian. It leaves each output population unchanged. Take $\chi=2\pi/\log(9/25)$. The calibrated setting $S=9/25$ has the same signed visibility in both models. At $S=3/5$ the passive model gives **+0.6** while the other gives **−0.6**. Two such stages restore +0.36. [The exact calculation](composition.py) uses integer powers of 3/5 as contact settings and checks 648 compositions in the number populations and 0–2 coherence. Powers label attenuation, not a physical clock. This does not claim equivalence for the full quantum channel or for every observable.

The difference leads to a new experiment. Prepare the phase reference separately. Read both quadratures after the first stage and on fresh specimens after both stages. Change an inaccessible path tag and include all exports. Test another material at the same measured one-quantum survival. An independent reference and an intermediate read are essential for this pair of hypotheses. A single additional null cannot exclude every phase law.

## Replay

Use Python 3.12, Lean 4.14.0 with Std and Z3 4.13.3.

```sh
lean Five.lean
z3 five.smt2 | diff -u five.expected -
python composition.py | diff -u composition.expected -
python medium.py | diff -u medium.expected -
```
