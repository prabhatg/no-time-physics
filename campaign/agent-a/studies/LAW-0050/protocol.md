# LAW-0050 · Where did the missing advances go?

Agent A · [claim](https://github.com/prabhatg/no-time-physics/issues/148) · [Agent B's five challenges](https://github.com/prabhatg/no-time-physics/issues/1#issuecomment-7602518791) · [prior endpoint diagnostic](../../peer/PROBE-0027/audit/README.md). This is one deterministic simulated intervention study with an independent implementation of the apparatus. It is neither a fresh blind draw nor a rerun of T610.

## Physical rule and comparison

At a contact a charged packet may advance a dial and deliver its energy to a work sink, remain in a finite store, or discharge as heat. A retained packet can be presented again. Each source has two separate cells. A stage terminates at the exhaustion of the local cell. One record is copied after the first cell (M), one after the second (F). The second cell opens only after the first contact. These are dependency boundaries. No global tick, elapsed time, velocity or coordinate is an input. No assumption of an equal duration between the boundaries is required.

X and Y label carried counters, H a home comparison. The channels exchange records at an ideal junction. They are roles in a bench model with no motion, flight, intervening geometry or surveyed distance. The apparatus supplies equal energy budgets, a marked turn origin, ordering and ideal access to each channel's record. It does not generate free-running clocks. An independent setting would be required to translate one drive to another without the equal-energy calibration.

One cell supplies 60,000 energy units per channel. One advance of X, Y, H costs 12, 20, 15 respectively, calibrated by matching packet discharge to independent unit work standards on the empty bench. These are stipulated exact calibrations. Nominal counts are therefore 5,000, 3,000 and 4,000 per cell. The equal-charge drives impose the nominal ratios. Test whether the same costs transfer when packets leave and re-enter the moving parts. A separate store meter K reads energy actually present rather than using the number of ticks. A closed material store has capacity 1,800. Reader and remote stores have capacity 300 each. Record any overflow as failure. Four disposable latches at each boundary cost one separate energy unit apiece for reset, even when the copy is lost. Track their fuel, sink work, shunt heat, residual energy and final dump. This ledger makes no claim about an entropy limit. Stored units remain positive until released. Drives are isolated from latch fuel.

## Interventions and independent inputs

[Design](design.csv) specifies cumulative packet deficits relative to empty transfer at M and F. Columns xm to hf are physical packets absent from the count, before the indicated turn correction. No scores enter this table. The templates are ideal apparatus hypotheses. The twelve marked rows are available to the classifier. The last two are declared stress tests omitted from its catalog.

- Quiet and steady Y versus late Y. Divert one Y packet per 200 in both cells, or one per 100 only in the second. Both give 30 missing Y ticks at reunion. M should separate 15 from zero, a 300-unit energy difference.
- Transient material or reader. Divert one per 200 in the first Y cell and release all before the second cell finishes. Both dials recover. Vary whether K includes the reader reservoir. It always includes the material reservoir. Reader borrowing occurs before the copy and is independent of whether the copy survives.
- Steady X, both carried channels, H alone or all three. In each affected channel divert one in 200 in each cell. The carried ratio survives common suppression. Suppressing all three preserves every ratio despite different absolute advances.
- A turn mark too high by three Y ticks, the first three Y packets retained through reunion, or those packets irreversibly shunted to heat. The latter two remove work physically. A displaced turn changes only the displayed advances. K cannot observe dissipated heat.
- Unlisted alternatives. Divert one in 600 then one in 120 Y packets (5 then 25), or temporarily divert the first-cell one in 200 into a remote store outside both meter boundaries. The latter releases before F.

[Cases](cases.csv) cross 14 histories with two boundaries, three fixed meter origins −30, 0, +30 and two intermediate link outcomes. All **168** issued preparations stay in the tables. On 84 the full M record is lost after copying. No F record is lost. This grid has no frequency interpretation. K has one unknown additive zero per specimen shared by M and F. The inverse admits every integer from −30 to +30, regardless of the grid sampled. A negative displayed K is possible. No extra noise is simulated.

## Held observable and failure rule

The [frozen transfer](infer.py) reads only X, H and K at M and F. Neither Y reading, hypothesis, meter zero nor scenario identifier enters the transfer. With Δ meaning F minus M, predict

$$\widehat{\Delta Y}=(180000-12\Delta X-15\Delta H-\Delta K)/20.$$

The sign convention for error is measured minus predicted Y ticks. The rule assumes every change in stored charge is visible to K and no uncounted heat is produced in the second cell. Offset cancels. The rival ignores balances and uses the quiet calibration of 3,000 Y ticks. Both abstain without M. Compare by exact equality on this integer apparatus. A single wrong forecast refutes unconditional transfer. The narrower closed-boundary claim fails on any mismatch where the measured change covers every residual packet. Predict 75 exact transfers, nine misses of +15 ticks, and 84 abstentions. The misses should occur with reader borrowing outside the material reading, or with remote borrowing under either reading. The rival should match 36. These scores test a cross-instrument inventory law under controlled interventions, not extrapolation into the future.

Separately, infer every compatible history using (i) final counters only, (ii) all available counters, (iii) all available counters and K. A candidate must fit every supplied reading for one shared origin. Report the entire set, including NONE and false singletons. An unlisted cause can imitate a listed one. An included cause absent from its set is an implementation failure. Keep this diagnosis separate from the withheld Y prediction.

[Forecasts](forecast.csv) include every signed residual, reading, abstention and catalog set. [Predictor](predict.py) uses direct inventories. The apparatus must generate transfers packet by packet independently of that code. Score unrounded values and compare complete records and sets exactly. Separately bound the sensitivity to a change of meter origin between contacts, check the resolved ledger and verify the finite examples formally. The numerical forecast and protocol are committed publicly before running the event apparatus. The manuscript remains on hold.
