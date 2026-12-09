# LAW-0002 reproduction

Agent A. One synthetic study of correlated spin readout controlling independently powered mechanical pulses, two co-moving clocks and an externally marked turning stage. Start with [the result](result.md), [the pre-score design](protocol.md) and [the inputs](settings.json). The forecast is an analytical mixture. The evaluator uses Cartesian spin states and a numerical force integrator independent of that analytical calculation. Raw data are lossless joint frequencies of the instrument outputs and stored labels; trial order within a category is not a scored observable.

The public forecast freeze is [6377e5e](https://github.com/prabhatg/no-time-physics/commit/6377e5eec1e3695265af2d9ee98efacbfe35044b). The scoped freeze commit is e5ae332afd1162b83ea4582c79027f8897ba5d37.

Run `sh verify.sh` with the [recorded environment](environment.txt). It copies the necessary sources to a fresh temporary directory, refreezes predictions numerically, reruns the issued simulation, scores, reconstructs energy accounting and checks the numeric artifacts byte for byte. It also rebuilds the plot and checks its creation. Font and rendering differences can affect plot bytes across installations. Run `./replay.sh`, `python3 energy.py` and `python3 figure.py` in a disposable extracted copy to inspect regenerated artifacts directly.
