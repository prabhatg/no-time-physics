import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace OrderTest

theorem gap (a b X J θ : ℝ) (hx : 0<X) (hj : 0<J) (ht : θ<2)
 (bal : 2*(b-a)*X=(2-θ)*J) : a<b := by
 by_contra! h
 have h₁ := mul_pos (sub_pos.mpr ht) hj
 have h₂ := mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr h) hx.le
 linarith

theorem velocity (a b v : ℝ) (hb : 0<b) (gap : a<b)
 (order : b*v≤a) : v<1 := by
 by_contra! h
 nlinarith [mul_le_mul_of_nonneg_left h hb.le]

theorem incompatible (a b X J θ : ℝ) (hx : 0<X) (hj : 0<J) (ht : θ<2)
 (bal : 2*(b-a)*X=(2-θ)*J) (order : b*1≤a) : False := by
 linarith [gap a b X J θ hx hj ht bal]

theorem photon (a b v g : ℝ) (hb : 0<b) (h : b*v=a) (k : b*g=a) : g=v := by
 exact mul_left_cancel₀ hb.ne' (k.trans h.symm)

theorem chain (speed : ℝ) (x t : List ℝ) (h : x.length = t.length)
 (edge : ∀ i : Fin x.length, x.get i ≤ speed*t.get (Fin.cast h i)) :
 x.sum ≤ speed*t.sum := by
 induction x generalizing t with
 | nil =>
   cases t with
   | nil => simp
   | cons a as => simp at h
 | cons a xs ih =>
   cases t with
   | nil => simp at h
   | cons b ts =>
     have hh : xs.length=ts.length := Nat.succ.inj h
     have step : a≤speed*b := by simpa using edge ⟨0, Nat.zero_lt_succ _⟩
     have rest : xs.sum ≤ speed*ts.sum := by
       apply ih ts hh
       intro i
       simpa using edge i.succ
     simpa only [List.sum_cons, mul_add] using add_le_add step rest

#print axioms gap
#print axioms velocity
#print axioms incompatible
#print axioms photon
#print axioms chain
end OrderTest
