# Independent physical check of the five-site gate

I received the proposed geometric threshold and the .95 success claim. I used no other evaluator or measured data. [Checks](fivecheck.py) and [output](fivecheck.log) use rationals for the finite inequalities, the input ensembles and the binomial tails. Decimal values are display approximations.

## What has to happen locally

Fix five stationary centers in one inertial frame of flat 3+1 spacetime. Supply a lower bound δ on **every** center separation by independent spatial metrology. Specify a nominal common launch, a deadline T, a bound ε on each timing edge including synchronization and latch uncertainty, and a radius r enclosing each local input event and output latch. Require

$$
c(T+2ε)+2r < √(12/7)δ.
$$

For illustration take δ = 100 m, T = 400 ns, ε = 5 ns and r = 2 m. Effective reach is 126.915 m versus a 130.931 m threshold. These are assumed tolerances, without a demonstration of suitable hardware. A receiver that redirects information to a remote latch changes the certified output location.

Each trial generates one fresh, unbiased, private bit at each site. Release it to all four other sites. Each site latches **four guesses**, one per remote bit, by its local deadline. Record the source bits independently. Treat missing, late, changed or unverifiable guesses as errors. Use trusted local write-once readouts, isolated from late channels, and bring the records together afterward. An irrevocable record is a physical assumption. Later software timestamps do not establish it. Predeclare starts and count failed preparations. Do not select successful launches after comparing data.

## Independent derivation and sharpness

An affine dependence among the five centers exists in three dimensions. Split its nonzero coefficients by sign and normalize each side to a probability vector. They have a common barycenter. With support sizes a and b, draw one independent point on each side. Their expected squared separation is the sum of the two variances, hence at least δ². For diameter D, each variance is at most half D² times one minus the sum of squared weights, by using two independent draws on that side. Thus

$$
δ^2 ≤ D^2(1-1/(2a)-1/(2b)) ≤ 7D^2/12 .
$$

The largest multiplier occurs at a=2 and b=3. Take a centered equilateral triangle and a centered segment on its perpendicular axis. Cross distances squared equal one third the squared triangle edge plus one quarter the squared segment length. Setting both squares to 12δ²/7 achieves the bound. Equality in the timing condition is insufficient.

At least one unordered pair cannot transmit either fresh bit in time, even via relays. Each corresponding guess succeeds with probability at most 1/2 by independence and no signaling. This uses the marginal distribution at the receiving site and remains true with shared entanglement. The **mean of the 20 directed correctness indicators** therefore has expectation at most .95. Drawing a uniformly random directed pair independently after latching gives the same bound. No random sampling is needed when all 20 are available.

The .95 is sharp for ideal point sites with δ ≤ cT < √(12/7)δ and no processing overhead. Set the triangle edge to δ and the segment length to √(8/3)δ. All nine other pairs have separation δ. Let each apex guess its own bit for the other apex. Both late guesses succeed or fail together. Exactly half the 32 equiprobable strings give all 20 correct. For cT below δ the point-site mean falls to at most .5.

## Stronger test and strongest attack

The probability of **all 20 correct in one trial** is at most .5, since success requires one particular inaccessible bit to be guessed. Squaring .5 assumes unjustified independence. The sharp layout above attains .5. In 24 fixed trials reject for at least 17 perfect rounds. Conditional on every prior history the null success probability must remain ≤.5. Coupling each successive indicator to a fresh uniform draw then bounds the tail by the binomial tail .03195733 even with memory. Under a specified alternative with conditional perfect-round probability ≥.8 the power is at least .91083. The latter is a design condition. It does not follow from the event graph. If an independent audit bounds the inaccessible bit's optimal guessing probability by .51 conditional on the past and available side information, the null tail rises to .03963. Failure probabilities of the audit itself require a separate error budget.

A prearranged uniform even-parity five-bit string defeats the test while every subset of up to **four** inputs remains independent and uniform. In the one-late-pair layout, each apex knows its own and the three equatorial bits in time. Their parity gives the other apex's bit exactly. All 16 allowed strings pass. Low-order randomness checks cannot certify the necessary intervention independence. Other failures include advance leakage, preselected trials, register overwrites, shared postselection, a timing reference influenced by the new bits, or distances certified only by the tested signals.

A violation would challenge the joint assumptions of flat-space localization, bounded speed, clock and ruler calibration, trusted records and independent interventions. A stationary scattering law alone gives no causal deadline, laboratory size or fresh-bit transport guarantee. A claim about emergence needs a physical prediction of that full trial under the same constraints.
