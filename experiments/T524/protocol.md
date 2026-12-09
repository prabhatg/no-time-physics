# Two contact orders with equal pump counts leave different terminal phase-reader responses

Can a register consisting only of pump counts determine the response of a later oriented clock contact?

Apply one x pump and one y pump to every identical z-polarized source in opposite orders. The count-only description identifies the trains; swapping the order provides the explicit rival forecast for each held-out endpoint. Two analysis contacts use the x polarization with a π sector phase and y polarization with a π/2 sector phase on separately prepared trains. Equal-axis and bisecting readouts provide order-insensitive controls.

Observe the terminal negative-port bit and the source endpoint top-mark bit with a calibrated material pointer. All inputs and controls are in inputs.json; all are held out from the independent meter calibration. Use the precharacterized .98 joint live fraction and a 32 ADC pitch with bounded ±3 ADC noise. Save each issued terminal pair as zlib-compressed little-endian signed 16-bit [port,ADC], where 2 and −999 denote the dead window. Correct all per-issue indicators by .98 and retain joint covariance. Flag errors larger than max(.003,4 per-issue SE). The candidate forms Kraus blocks from Clebsch–Gordan coefficients; the acquisition matrix uses total spin diagonalization and the open-system partial trace. No fitted rates, clocks or durations enter the transfer.

The two phase readers use independent trains from the same specified source ensemble. The sector phases, axes, partial-trace model and spatial pointer marks are inputs. This does not establish autonomous clock rates or an absolute elapsed interval.
