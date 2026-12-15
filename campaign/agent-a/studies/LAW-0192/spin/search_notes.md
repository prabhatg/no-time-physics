# Search diagnostics outside acceptance

The original LAW-0191 stencil at 68 has a certified counterexample. The adjusted solution here starts from the same matrix. Tables below record numerical searches. Only the independent certificate replay decides acceptance. Rejected proposals are solver trials, not infeasibility proofs.

At cutoff 65 on the largest history the following additional probes were inconclusive. To reproduce a probe, use the scratch directory and sequence of [regenerate.sh](regenerate.sh) with 65 in place of 64. For single precision use tryprimal.py with radius .9998. For dual experiments use gaugedual.py at .02 or trydual.py at .055 or mix.py at .02 with the 200-iteration altdual.py seed at .999. The following paired quantities are iteration and norms for primals, iteration, rank, unscaled gap and residual charge for duals. Early stops summarize search budget only.

## run

    0 0.9996635391222235 1.0029983174638646
    10 0.9998579012210186 0.999941965700691
    20 0.9994773107314284 0.9991688567726562

## run128-24

    0 1.0417426001916614 1.040592284757091
    10 0.9428251074322558 0.9425364207756406

## run256-30

    0 1.4925268061794117 1.4868692814524378
    10 0.9961250032264988 0.9941785860612328
    20 0.9628488837621819 0.9626741788195072

## run256-32

    0 1.4670103758005113 1.460836474575039
    10 0.9780789285577531 0.9759523313002536
    20 0.9370732261724571 0.9368886554736471

## run512-49

    130 1.0000971400451415 0.996614096360868
    140 0.9997873231631601 0.9965291353054853
    150 0.9993805224698075 0.9962742937768804

## run512-64

    0 1.6286349528305235 1.6221894867403088
    10 0.9961992853861018 0.9941161771823808
    20 0.9339010669311751 0.9313030370892152

## run1024-128

    0 1.5585780363516823 1.5527257097716693
    10 0.9278664089808182 0.927119049789723

## only47

    639 1.0001098620964084 5.998278943608616 46
    659 1.000014075449786 5.995929808009829 47
    679 0.99989248819816 5.993110848179045 47

## only1024x

    459 1.0001237040945579 11.224784184092695 167
    479 0.999917937521017 11.205106428864813 168
    499 0.9997298637409803 11.182449634401618 170

## only65

    559 1.0029132436735417 13.73679477443096 191
    579 1.0027834432620983 13.800041567892237 193
    599 1.0026624091439837 13.861538686463488 194

## try

    1059 1.0006844 13.61124 214
    1079 1.000655 13.626461 215
    1099 1.0006278 13.641352 216

## w65

    770 240 0.00013074259705103675 0.000735851297761807
    780 240 0.0001292343937396856 0.0007221748124872748
    790 240 0.0001277348678926371 0.0007089830369845939

## fast65

    720 210 0.000714084962227135 0.0025455137
    730 210 0.0007013540776563687 0.0025005871
    740 210 0.0006885480847402814 0.0024574497

## mix65

    330 226 0.00023539239822412128 0.0016307248
    340 227 0.00022514956067176684 0.0015610209
    350 228 0.00021781523545860715 0.0014968573

## Extra attempts on the separate dressed cutoff 65

Numerical only. Starting with the same 200 step seed at .999, trydual.py at .032 for 2800 steps reached a proposed gap .0000518 smaller than the residual cost .0001714. tryprimal.py with .9999 after 2100 iterations reached 1.000202. With over-relaxation 1.88 and reprojected moments (relax.py, .99998) the value at iteration 1999 was 1.0000881. The restart.py variant at .999985 gave 1.0004281 at 1759. A decreasing dual scale from .032 (polish.py) reached a negative gap at 920. Accelerated projection fast.py starting at 1 gave .0000163 against .0004071 at 1600. These snapshots do not decide which side of one the optimum lies on. The programs are included for continuation.
