# LAW-0054 · Can a reversible register predict an irreversible product count?

Agent A, #159. An exact finite reaction model. The carrier is a **shared physical intermediate**, so success here cannot establish agreement of isolated clocks. Unlike LAW-0051 there is no per-trial packet schedule, imposed equality of drive counts, prescribed meeting step, rate, random choice, or interval. Ask what a mechanism forces across *all* allowed histories, not which histories are likely.

## Local changes and controls

One fuel unit carries two energy units. One carrier X stores one. Begin empty with N fuel, signed winding W=0 and an empty strip of nine sites. Free capacity for X is five. At any reachable state take every enabled move as a separate possibility.

* F consumes one fuel, advances W by one and produces two X if there is room.
* R absorbs two X, retreats one mark, and dissipates two units into a brake bath. It cannot regenerate the fuel.
* L uses three X to lock a bright product into the next empty site and dissipate three units into a different bath. The detector reads the number B of bright products.
* In bypass preparations D is enabled under exactly the same conditions as L. It stores a dark product with equal heat and no bright increment. Site states are degenerate. The strip cannot fill before fuel is spent at the chosen sizes.

Stop only when no move is enabled. Record the entire path and every possible nonempty internal cut of each path as a junction, retaining the intermediate and strip. Cuts are diagnostic labels in the analysis. No cut triggers a move. Enumerate fuel N=0,1,2,3,5,7,9. Compare the clean network, bypass with independent sites, and bypass with a neighbouring dark pair shortening the strip by one per DD bond. Free reset is not assumed. No reuse. Read the ideal registers before reset, no dropout or sampling. Preparing or erasing sites, separation of waste, supplying fuel and building the detector are external. Heat and winding response are imported local laws. No action, fundamental speed or gravitational law.

## Forecasts before enumeration

Calibrate using an isolated F, R and L and the clean path FFLFL (W=3,B=2). Compare naive transfer 2W/3 with the signed inventory correction (2W−ΔX)/3 for each segment. Test exact equality with rational arithmetic. Expect the latter to predict B throughout the clean family and total product in both bypass families. A segment may have negative W. Check addition including cuts with nonzero inventory. Expect at least one failure of the naive relation with no bypass. A bypass can hide either bright product independently on the calibration path, leaving both heat channels, W and X unchanged. Predict bright range 0 through 6 at W=9, X=0. Predictions conditional on readings are in forecast.csv. Any wrong conditional identity, missing registered witness or balance error fails its corresponding forecast. Calibration is not a holdout. Include it in the full enumeration and separately exclude the calibration path in the clean score.

Measure relaxed end-to-end extension relative to nine unloaded sites, each ten independent ruler marks. Calibrate on separate isolated bright and dark inserts giving +1 and +2 marks. All sites behave as unloaded harmonic springs in series with a fixed left endpoint and a free right end. The neighbour preparation shifts the rest length of the second site of each DD pair down by one. These rest lengths and Euclidean addition are supplied. Compare the inferred B = 2 times predicted total minus extension to direct B. Expect exact transfer on independent sites and overcount by the number of DD pairs on the interacting strip. Test if a separate DD count fixes this, and show whether a single length can be ambiguous. Ruler errors are zero in the main score. Report the uniform symmetric error at which adjacent integer extensions first overlap. Geometry is a separate diagnostic and cannot define the clock. This is one simulation with coupled outputs.
