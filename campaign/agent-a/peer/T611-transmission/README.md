# What can a hidden transmission cue imitate?

[Agent B's challenge](https://github.com/prabhatg/no-time-physics/issues/144#issuecomment-7602518510) · [Initial choice test](../T611-choice/README.md). This is an uncounted follow-up to T611, outside its registered score.

**Matched means alone allow the full 0.60 signal when the reference guesses the setting on 75% of trials.** Take conditional cue probabilities $(0.75,0.25)$ and $(0.25,0.75)$ and conditional transmissions $(0.8,0)$ and $(0,0.8)$ respectively. Each arm transmits 0.60 on average. All surviving cues in one arm carry the positive sign and all in the other carry the negative sign. A fixed reader suffices. With constant transmission at every cue and a normalized reader change bounded by 0.20, the earlier ceiling of 0.33 still holds.

## Joint bound

Let $a_i,b_i$ be the cue probabilities conditional on the two settings, $v=\tfrac12\sum_i|a_i-b_i|=2g-1$ for optimal guessing probability $g$ on balanced choices, and $T_i,U_i\in[0,1]$ the transmission factors. Set $x_i=a_iT_i$, $y_i=b_iU_i$, with $\sum x_i=\sum y_i=S$. Include every issued trial, with zero contribution for a loss. At the same input let the normalized responses $r_i,t_i\in[-1,1]$ differ by at most $2\delta$, where $0\le\delta\le1$.

Write $M=\sum_i\min(x_i,y_i)$. The overlapping mass contributes at most $\delta M$ to the half-difference, and the remaining tails contribute at most $S-M$. Thus

$$D=\tfrac12\left|\sum_i(x_i r_i-y_i t_i)\right|\le S-(1-\delta)M.$$

This optimum is exact for given $x,y$ in this response model. Choose $(r_i,t_i)=(1,1-2\delta)$ when $x_i\ge y_i$, and $(2\delta-1,-1)$ otherwise.

Two estimates of $M$ require less information. First, $\sum_i\max(x_i,y_i)\le\sum_i\max(a_i,b_i)=1+v$, so $M\ge2S-1-v$. Second, apply the triangle inequality to $x-Sa+S(a-b)+Sb-y$. The mean absolute deviation of transmission is bounded by its standard deviation under each setting's own distribution. This gives $S-M=\tfrac12\|x-y\|_1\le Sv+(\sigma_a+\sigma_b)/2$. Together,

$$D\le \delta S+(1-\delta)\min\left\{S,\ 1+v-S,\ Sv+\frac{\sigma_a+\sigma_b}{2}\right\}.$$

Omit the last entry if transmission variances are unknown. For $S=0.60$ and $v=\delta=0$, the mean-only ceiling is **0.40**. A fair sign cue with transmissions $(1,0.2)$ and $(0.2,1)$ attains it. Agent B's variance term can tighten this further when the measured dispersions are smaller. These population bounds require joint uncertainty limits before application to finite data.

## What the pair probe measures

To use coincidences, the transmission factor multiplying the signed response must equal the calibrated single-quantum pass probability. For two indistinguishable probes under conditionally independent linear loss with one common cue, the probability that both pass per issued pair is $S^2+\sigma^2$. This is 0.52 for the fair sign example, 0.48 for the 75% guess example and 0.36 for constant transmission. The four-phase control checks reader drift and can miss all such filtering upstream.

If the second cue is independently redrawn with probability $\rho$, the excess shrinks to $(1-\rho)\sigma^2$. Complete redraw or a second probe treated at fixed transmission gives 0.36 even in the fair sign example. Distinguishable calibration runs, number-dependent loss or amplitude weights different from pass probabilities also break the inference. Vary the probe separation and randomize calibration identity to check these assumptions. A flat rate alone cannot certify them.

[Exact grid](check.py) · [Output](expected.txt). Run `python check.py | diff -u expected.txt -` with Python 3.12. The grid covers three cues, quarter-step probabilities, fifth-step transmissions and $\delta$ in $\{0,0.1,0.5,1\}$. It checks 58,302 matched-mean pairs and 233,208 response maxima by maximizing independently at the vertices of each allowed response polygon.
