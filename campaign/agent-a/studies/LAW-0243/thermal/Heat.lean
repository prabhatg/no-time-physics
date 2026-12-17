import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Crossover
-- S=s/T³, G=Θ_T/T³. dS and dD denote derivatives with respect to log T.
theorem consistent (S D dS dD G e p de dp : ℝ)
    (hS : dS=G) (hD : dD=G-4*D)
    (he : 4*e=3*S+D) (hp : 4*p=S-D)
    (hh : 4*de=3*dS+dD) (hk : 4*dp=dS-dD) :
    4*e+de=3*S+G ∧ 4*p+dp=S ∧ e+p=S := by
  constructor
  · linarith
  constructor <;> linarith

theorem cool (S C h U : ℝ) (hc : 0<C) (hu : C*U = -3*h*S) :
    U = -3*h*S/C := by
  apply (eq_div_iff (ne_of_gt hc)).mpr
  rw [mul_comm,hu]

theorem response (r F U AU h2 dH a : ℝ) (hh : h2=r)
    (hD : dH=F/2-2*h2) (ha : a = dH*U+h2*AU) :
    -a-3*h2*U= -r*(U+AU)-F*U/2 := by rw [ha,hD,hh]; ring

theorem projected (p v h U a b da db dp dv : ℝ)
    (h1 : da=b) (h2 : db=3*h*b-a)
    (h3 : dp=v-h*U) (h4 : dv= -p-3*h*v) :
    da*p + a*dp + db*v + b*dv = -a*h*U := by
  rw [h1,h2,h3,h4]
  ring

theorem compact (T P dP d2P : ℝ) :
    (T*dP-P)-3*P = T*dP-4*P ∧
    (dP + T*d2P - dP)-3*dP = T*d2P-3*dP := by
  constructor <;> ring

theorem loss (s e v : ℝ) (hs : 0<s) (he : 0<e)
    (hp : v^2>0) : 0 < e*v^2/s := by exact div_pos (mul_pos he hp) hs

#print axioms consistent
#print axioms cool
#print axioms response
#print axioms projected
#print axioms compact
#print axioms loss
end Crossover
