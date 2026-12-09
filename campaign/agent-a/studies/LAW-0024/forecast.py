"""Generate forecasts from mechanical commissioning counts only."""
import numpy as np
from model import MODELS, distribution, draw_standards, read_json, write_json
commission = read_json('calibrate.json')['mechanical'][0]
forecast = {}
for model in MODELS:
    labels, expectation, covariance, weights, _ = distribution(draw_standards(True), model, commission)
    nominal = distribution(draw_standards(False), model, commission)
    forecast[model] = {'labels': labels, 'nominal': nominal[1].tolist(),
                       'expectation': expectation.tolist(), 'covariance':covariance.tolist()}
forecast['calibrated_route_I_fraction'] = {'nominal':float(nominal[3][0]), 'sigma':float(weights.std())}
forecast['nominal_phase_amplitudes'] = {n: arr[:,0].tolist() for n,arr in nominal[4].items()}
write_json('forecast.json',forecast)
