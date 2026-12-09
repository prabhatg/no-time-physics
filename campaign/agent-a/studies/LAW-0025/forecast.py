"""Freeze LAW-0025 forecasts from third-return commissioning counts only."""
from model import distribution, draw_standards, read_json, write_json

commission = read_json("commissioning.json")["third_return"][0]
result = {}
for name, weight in (("ordered", None), ("all_II", 1.), ("all_III", 0.)):
    labels, mean, covariance, weights, arguments = distribution(
        draw_standards(True), commission, weight
    )
    nominal = distribution(draw_standards(False), commission, weight)
    result[name] = {
        "labels": labels,
        "mean": mean.tolist(),
        "covariance": covariance.tolist(),
        "nominal": nominal[1].tolist(),
    }
result["commissioned_II_fraction"] = {
    "nominal": float(distribution(draw_standards(False), commission)[3][0]),
    "sigma": float(distribution(draw_standards(True), commission)[3].std()),
}
result["nominal_phase_arguments"] = {
    str(h): values[:, 0].tolist()
    for h, values in distribution(draw_standards(False), commission)[4].items()
}
write_json("forecast.json", result)
