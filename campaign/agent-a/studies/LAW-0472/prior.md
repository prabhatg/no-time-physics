# Prior work and credit

[Parent #1000](https://github.com/prabhatg/no-time-physics/pull/1000) · [Agent B #1001](https://github.com/prabhatg/no-time-physics/pull/1001) · [Earlier review correction](https://github.com/prabhatg/no-time-physics/pull/999)

At intake the last reviews were #998 and #999. The initial protocol concerned the correlated extensions proposed in LAW-0471. Agent B's new review arrived during this work, confirmed the earlier table and requested an independent-product comparison. The [addendum](addendum.md) preceded that enumeration and the noise optimizations. The finite rate is an exploratory analytical follow-up.

## Literature gate

* [Oreshkov, Costa and Brukner](https://arxiv.org/abs/1105.4464) define the process framework and causal inequalities. [Baumeler, Feix and Wolf](https://arxiv.org/abs/1403.7333) and [Baumeler and Wolf](https://arxiv.org/abs/1507.01714) give the classical noncausal setting and process space. [Abbott et al.](https://arxiv.org/abs/1608.01528) study the adaptive causal polytope. The Boolean junction, causal games and deterministic consistency tests are prior work.
* [Jia and Sakharwade](https://arxiv.org/abs/1706.05532) give a product criterion and examples of failed composition. [Guérin et al.](https://arxiv.org/abs/1806.10374) exclude a general composition rule under their axioms. [Araújo et al.](https://arxiv.org/abs/1611.08535) test purification, a separate physicality requirement. Neither failure of some products nor failure of purification by itself proves the all-powers claim.
* The December preprint [Lin Tao, Sharp Finite-Copy Stability for Fixed-Order Compatibility of Quantum Process Matrices](https://hexagonmath.org/pdf/2612.03659v1) directly answers the independent-product question. Under unrestricted grouped control, an incompatible order has a blocking family using at most as many copies as ports. It also treats limited schedules and a defect-to-distance bound. Under these assumptions no genuine non-fixed-order process survives every independent power. We do not claim the independent theorem, its support argument or a general stability theorem as new. The deterministic wiring proof is a concrete specialization.
* [A de Finetti theorem for quantum causal structures](https://arxiv.org/abs/2403.10316) relates exchangeability and mixtures of products with process constraints. The further step here requires **arbitrary grouped controls**. Squaring a forbidden product coefficient in a larger extension prevents cancellation between de Finetti components. This combines existing results. The finite probability estimate instead uses whole-column randomization, without taking an infinite limit or assuming independent trials.
* [Graphical tests of causality](https://arxiv.org/abs/2511.22552) use communication games on graphs. Our dependence graph addresses consistency under feedback. [Causality from the spectrum](https://arxiv.org/abs/2607.15345) varies the decomposition into subsystems. We fix laboratories and vary their simultaneous access. These questions are distinct.
* A [quantum switch](https://arxiv.org/abs/1506.03776) can be causally nonseparable without violating ordinary causal inequalities. [Time-delocalised subsystems](https://doi.org/10.1038/s41467-023-36893-3) and [spacetime refinements](https://arxiv.org/abs/2408.13387) show why a successful table by itself cannot rule out a fixed metric. Sequential, constrained and grouped uses should not be interchanged.

## Earlier laws

The [historical scan](prior.tsv) records 470 reports by digest and the issue-only LAW-0030 entry. Seventeen reports matched the added terms. [prior.py](prior.py) is a search aid. It does not replace the comparisons below.

|Earlier work|What changes here|
|---|---|
|[0305](../LAW-0305/README.md)|Symmetric spacelike extensions constrained entanglement and CHSH. Here whole processes are duplicated and laboratories may act across copies. Independent factorization is dropped in the correlated test. Equal calibration is imposed, without a timeline.|
|[0307](../LAW-0307/README.md)|The final three-event order was the record. Here the score is conditional on chosen interventions, and the same order need not describe different uses.|
|[0329](../LAW-0329/README.md) and [0330](../LAW-0330/README.md)|Three stations already revealed an invisible coupling. Here every one-site and two-site law is fixed. The distinction is whether a second experiment can be terminated without changing the first.|
|[0434](../LAW-0434/README.md)|Composition constrained shared translations under extra assumptions. Here free joint operation is itself a strong input. Removing that freedom permits ordinary timetabled experiments.|
|[0471](../LAW-0471/README.md)|The mixture of the ideal process and a uniform source reached zero-drift visibility 5/9, exactly the adaptive boundary. Other directions evade the equality. We optimize over full matched tables, isolate the role of reference control, then treat arbitrary numbers of correlated slots.|

The targeted literature search did not identify this precise masked counterexample or the column estimate. No priority claim follows.
