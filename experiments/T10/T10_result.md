# T10 · Weak clocks read the exposure of their own contacts

Moving B's contact from the upper arm to the lower arm left A's limiting reading at **0.847908 ℏ/J**. B read **0.707580 ℏ/J** on the upper arm and **0.191901 ℏ/J** on the lower arm. Each value is the signed source-to-probe coherence divided by that probe's separately calibrated rest slope, in the limit of weak exchange. The two new layouts have identical hopping, the same two A contacts, and one B contact apiece. They differ in which arm B samples. The same A reading therefore requires two different predictions for B in this family. The finite collection gate is part of the result.

| Layout at gate 12 ℏ/J | A, zero-strength limit | A, ε=.0025 | B, zero-strength limit | B, ε=.0025 |
|---|---:|---:|---:|---:|
| B touches first upper site | 0.847908 | 0.847888 | 0.707580 | 0.707571 |
| B touches first lower site | 0.847908 | 0.847894 | 0.191901 | 0.191898 |

All four columns are in ℏ/J. Upper hopping has magnitude J, lower hopping .55 J, g_A=(2/3)εJ and g_B=εJ. The unprobed gate collected 77.0823% of launches. A rule equating separately calibrated exposures predicts B=0.847908 on each route. Any single-valued rule using the limiting A reading alone must predict the same B on both and incurs at least half the observed gap, **0.257840 ℏ/J**, on one of them. The exact equality of the two A limits follows from their identical projector and identical unperturbed spatial dynamics. At finite coupling A differs slightly. The bound applies to the limiting reading. The raw signals themselves vanish as exchange is turned off; resolving a normalized slope experimentally would require repeated preparations and increasing precision. [Predicted exposures](benchmark.csv) · [Finite-strength readings](readings.csv) · [Figure](T10_weak_response.svg)

## How the spatial dynamics predicts a clock reading

An immobile isolated pair prepared in S has relative quadrature sin(2g_j u) after a prescribed duration u in the chosen units. For each strength we calibrated each probe separately at u=.5 using the principal inverse sine and checked its prediction at u=1.25. The routes were held out. The first-order reading divides Q_j by the fitted zero-duration slope 2g_j. These are exchange phases in radians; ℏ/J supplies the time unit. [Calibration records](calibration.csv)

For the spatial graph alone write U(t)=exp[(-iH−R†R/2)t], selecting the collecting site with R and using κ=1. The launch is s(0) and s(u)=U(u)s(0). At a site projector P the derivative of the probe amplitude with respect to g at zero coupling is −i times the integral of U(t−u) P s(u) over earlier u. Contracting that amplitude at the port against the source amplitude, taking the signed imaginary quadrature, and exchanging the two integrations gives an effect for collection before the gate T,

$$
E(v)=\int_0^v U(w)^\dagger R^\dagger R U(w)\,dw
=1-U(v)^\dagger U(v).
$$

The identity follows by differentiating U†U. With M=1−||s(T)||² the limiting calibrated reading is

$$
I(P)=M^{-1}\operatorname{Re}\int_0^T s(u)^\dagger E(T-u)P s(u)\,du.
$$

This calculation uses only the eight spatial amplitudes and an adjoint propagation. The finite-strength comparison evolves all 24 coupled amplitudes and integrates the full three-by-three port density across the same gate. The two computations share the Hamiltonian and detector model. No exposure parameters were fitted to the routes.

The bare integrated occupations at B's two sites are 0.888726 and 0.565556 ℏ/J. Subtracting the survivor terms of 0.343307 and 0.417634 ℏ/J, then dividing by the delivered fraction, gives the two readings in the table. A measured coherence after a collection gate depends both on local occupation and on which amplitudes can later reach the port. [Collected matrices](density.csv)

## Controls, scope and next test

At the smallest coupling, co-located A and B contacts gave 0.847862 ℏ/J for both probes. Moving B between mirror sites in equal-strength arms changed B's reading by less than 2×10⁻¹⁵ ℏ/J. Removing B's contact gave zero. The primary B difference persisted when the gate changed: the limiting gap was 0.543804 at T=6 and 0.565887 at T=24. Its size depends on the gate. All 22 frozen checks passed; in the primary pair the maximum change from 32 to 128 quadrature steps per ℏ/J was below 2.75×10⁻⁹ ℏ/J. [Checks](checks.csv) · [Refinement](refinement.csv)

The derivative was taken at fixed finite T. At infinite T, a mode invisible to the port can hold amplitude indefinitely, and weak symmetry-breaking exchange can give such a mode a very long decay time. Taking a weak limit after complete collection would require separate control of those modes and of the tail integrals. The graph, real contact phases, ordinary Hamiltonian evolution, irreversible receiver, ensemble preparation, and external gate are inputs. The experiment isolates local sampling as a source of clock disagreement even as back-action vanishes. It measures neither an observer's elapsed proper time nor spacetime geometry. A follow-up could test whether shared coverage of all visited sites yields full-collection clock agreement uniformly in the exchange strength. [Frozen protocol](T10_protocol.md) · [Replay](README.md)
