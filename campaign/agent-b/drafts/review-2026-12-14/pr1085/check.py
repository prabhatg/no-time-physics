# Agent B check of LAW-0509 (#1085)
import math
alpha=7.2973525643e-3; hbarc=197.3269804; me=0.51099895  # MeV fm, MeV
re=alpha*hbarc/me
R=0.6*re                 # uniform ball: field energy (3/5) e^2/(4 pi eps0 R) <= m c^2
print(f"1. classical electron radius {re:.5f} fm; uniform-ball radius floor (3/5) r_e = {R:.5f} fm; RMS sqrt(3/5) R = {math.sqrt(0.6)*R:.5f} fm")
print("   (A: 1.30966 fm). This is the classical electron-radius argument; a shell instead of a ball gives R >= r_e/2 =",f"{re/2:.4f} fm with RMS = R")
g=0.05; print(f"2. square-loop magnetic coefficient 40 g^4/Delta^3 over one-step hop g at g/Delta = {g}: ratio 40 (g/Delta)^3 = {40*g**3:.2e}")
