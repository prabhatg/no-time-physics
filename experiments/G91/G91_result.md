# G91 · A third probe separates selective waits, and still has an exact blind spot

Three links with four waits and four links with two waits gave the same mean reading for **every** probe: 15 exchanges for light, 25 for matter and 30 for C. A separately calibrated feature of the new C probe distinguished these selective endpoints. Its count variance was **6 versus 8 exchanges squared**. Dividing by the two-unit variance on the one-link reference gave the builder's one-way extents **3 and 4**. When the endpoint reproduced the complete transit response of C as well, **every accessible source and mobile record was identical** on the two physically different chains. This is an exact counterexample to universal distance identification by these probes.

| Endpoint test | Physical links and waits | C variances | C link-unit estimates | Full C return-record TV distance |
|---|---|---|---|---:|
| Selective G89 imitator | (3,4) vs (4,2) | 6 vs 8 | 3 vs 4 | 9/128 = 0.0703125 |
| Second selective holdout | (2,6) vs (5,0) | 4 vs 10 | 2 vs 5 | 7/32 = 0.21875 |
| Every wait copies transit | (3,4) vs (4,2) | 10 vs 10 | 5 vs 5 | 0 |
| Two of the shorter route's waits copy transit | (3,4) vs (4,2) | 8 vs 8 | 4 vs 4 | 0 |

Light and matter have zero total-variation distance (TV) in all four rows. Their G89 differential ruler reads 5 on both sides of every row. TV refers to the entire joint distribution of source count H, mobile count N and binary phase mark at the source. It measures how different the ensembles are; a nonzero TV does not imply certain classification on a single launch. [All species and network protocols](pair_scores.csv) · [Count distributions](G91.svg)

## How the independent calibration works

On a real link, C must perform two local exchanges. A balanced detour then produces either zero or two more. A selective wait instead requires exactly three exchanges. The isolated means are 3 in both specimens. Their variances are 1 and 0. With independent flags and L ordinary links in each direction, Var(N_C)=2L for selective stops, independent of the number of waits. The one-link apparatus with three ordinary waits fixes the ruler unit. Only the observed C histogram and that reference are needed for the estimate. The comparison requires repeated prepared launches; it does not supply a single-trip distance or an absolute length in meters. The one-way microscopic quantity here is graph edge count in the specified apparatus. [Isolated kernels](isolated_calibration.csv) · [Reference and estimated extents](extents.csv)

G89's ordinary light/matter control also reproduced its original matter TV of 231/512 and zero light TV. A zero-link reference with three ordinary waits had C variance zero despite a mean mobile C count of 9. Reversing the source/turn roles with the equivalent responder preserved every tested return distribution. Inherited phase response was implemented exactly: each accepted exchange has cos θ=15/17 and sin θ=8/17, reproducing G88's single-hit mark 64/289 with the principal rotation. Conditioned on n exchanges the mark probability is sin²(nθ). Equal count laws therefore also yield equal joint count/phase laws. [Returned probabilities](readouts.csv) · [Inherited phase input](G88_calibration.csv)

## Why partial material mimicry is enough

Let S=2L+D be the total number of stages and J=2L+C_e the number that implement the C traversal law, where C_e is the number of fully cloning endpoint stages. For selective and cloning mixtures, the count laws are

$$
N_{light}=S+\operatorname{Bin}(S,1/2),\qquad
N_{matter}=2S+\operatorname{Bin}(S,1/2),\qquad
N_C=3S-J+2\operatorname{Bin}(J,1/2).
$$

The last law has mean 3S and variance J. Adding one link to each leg while removing two cloning endpoint stages leaves S and J unchanged and preserves every full distribution. The mixed case shows that even a partly distinctive endpoint can hide a one-link difference. A fourth probe or access to hidden forwarding events would need independently different coupling to add information. A hypothetical additional probe with the same full stage kernel would inherit the ambiguity. [Exact arithmetic witnesses](formal/response_shape.smt2)

## What the source clock counts

The source arms a local counter on launch. At each stage a controller sends a request back along the physical reciprocal links. Reception increments the source counter and triggers permission to proceed. On reunion the source stops the counter. This intervention replaces G89's unspecified ordering of free source ticks with an explicit causal rule. On the selective (3,4) route, prompt service gave **10 source ticks** and required **42 hidden forwarding events**. Giving each message hop three internal forwarding events raised the hidden work to **126** with identical source and mobile distributions. Requiring an extra request at every stage instead gave **20 source ticks** and 84 hidden forwards, with the same mobile counts and phases. Source ticks thus quantify serviced communications. An observer with an independent timing standard for transit or access to message hop counts would be measuring a different set of observables. [Message accounting](message_ledger.csv) · [Rendezvous trace](causal_trace.csv)

The [original protocol and forecast commits](G91_lock_objects.json) can be reconstructed from the published files. The forecasts used isolated kernels and a probability-generating-function composition. A separate evaluator executed the addressed event protocol, enumerated up to 1,024 binary histories per preparation and advanced the mobile and phase registers. Its maximum mobile count was 40 in an 80-position register. All **611 exact checks passed**, including all 1,980 joint probability rows. Z3 returned `unsat` for a pair with different physical lengths but equal shapes using selective cells alone, and `sat` for each of the specified complete and partial clone witnesses. The SMT queries establish the integer shape statements. Their connection to the physical observations comes from the kernel derivation and the event enumeration. Graph adjacency, local couplings, phase-per-exchange calibration, independent flag law, source messaging rules, and one reference unit are supplied. [Checks](checks.csv) · [Design](G91_protocol.md) · [Replay](README.md)
