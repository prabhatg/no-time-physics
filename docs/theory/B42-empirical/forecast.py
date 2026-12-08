"""Propagate the Cs calibration and two mass inputs without target access."""
from decimal import Decimal as D, getcontext
import json
from pathlib import Path

getcontext().prec = 40
c = json.loads(Path("calibration.json").read_text())
def value(key):
    return D(c[key])

ratio = value("relative_mass_Cs133") / value("relative_mass_Rb87")
uc = value("u_relative_mass_Cs133") / value("relative_mass_Cs133")
ur = value("u_relative_mass_Rb87") / value("relative_mass_Rb87")
cov = value("mass_correlation") * uc * ur
hcs = value("h_over_m_Cs_m2_per_s")
target = hcs * ratio
u_target = target * ((value("u_h_over_m_Cs_m2_per_s") / hcs)**2 + uc**2 + ur**2 - 2*cov).sqrt()
pred = {"inverse_alpha_prediction_for_each_target":c["inverse_alpha_Cs"],
        "u_inverse_alpha_prediction":c["u_inverse_alpha_Cs"],
        "h_over_m_Rb_prediction_m2_per_s":format(target, ".15e"),
        "u_h_over_m_Rb_prediction_m2_per_s":format(u_target, ".12e")}
Path("predictions.json").write_text(json.dumps(pred,indent=2)+"\n")
