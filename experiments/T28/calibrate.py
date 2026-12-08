"""Isolated two-port tomography with real and quadrature bypass references."""
import argparse
import math
from pathlib import Path
from network import write_table


def bench(out):
    raw,models=[],[]
    specs=(("blank",0.),("A",.10),("B",.20),("H",math.pi/4),("M",math.pi/2))
    for label,angle in specs:
        c,s=math.cos(angle),math.sin(angle)
        recovered=[]
        for j in range(2):
            col=[]
            for i in range(2):
                a=complex(c if i==j else 0.,-s if i!=j else 0.)
                re_plus,re_minus=(abs(1+a)**2/4,abs(1-a)**2/4)
                im_plus,im_minus=(abs(1j+a)**2/4,abs(1j-a)**2/4)
                ar,ai=re_plus-re_minus,im_plus-im_minus
                col.append(complex(ar,ai))
                raw.append(dict(material=label,input="RL"[j],output="RL"[i],real_plus=re_plus,
                                real_minus=re_minus,imag_plus=im_plus,imag_minus=im_minus,
                                measured_re=ar,measured_im=ai))
            recovered.append(col)
        cf=(recovered[0][0].real+recovered[1][1].real)/2
        sf=-(recovered[0][1].imag+recovered[1][0].imag)/2
        models.append(dict(material=label,theta=angle,cos=cf,sin=sf,
                           theta_fit=math.atan2(sf,cf),rest_p_L=abs(recovered[0][1])**2,
                           rest_Q=-2*(recovered[0][1]*recovered[0][0].conjugate()).imag))
    write_table(out/"bench.csv",raw)
    write_table(out/"calibration.csv",models)


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--out",type=Path,default=Path(__file__).resolve().parent)
    out=ap.parse_args().out
    out.mkdir(exist_ok=True,parents=True)
    bench(out)
