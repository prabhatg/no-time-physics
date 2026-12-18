import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Ward

abbrev Coeff := ℝ × ℝ × ℝ × ℝ × ℝ × ℝ × ℝ
abbrev Defects := ℝ × ℝ × ℝ × ℝ × ℝ × ℝ

def split : Coeff → ℝ × Defects
  | (u,v,a,b,c,d,e) => (a,u,v,b+a,c+2*a,d-2*a,e)
def assemble : ℝ × Defects → Coeff
  | (a,u,v,i,j,k,e) => (u,v,a,i-a,j-2*a,k+2*a,e)
def fp (a : ℝ) : Coeff := (0,0,a,-a,-2*a,2*a,0)

theorem leftInverse (x : Coeff) : assemble (split x) = x := by
  obtain ⟨u,v,a,b,c,d,e⟩ := x
  simp [assemble,split]
theorem rightInverse (x : ℝ × Defects) : split (assemble x) = x := by
  obtain ⟨a,u,v,i,j,k,e⟩ := x
  simp [assemble,split]
theorem linearSplit (x y : Coeff) (r : ℝ) :
    split (r • x + y) = r • split x + split y := by
  obtain ⟨a,b,c,d,e,f,g⟩ := x
  obtain ⟨i,j,k,l,m,n,o⟩ := y
  simp [split,Prod.smul_mk,Prod.mk_add_mk]
  exact ⟨by ring, by ring, by ring⟩
theorem codimensionSix (x : Coeff) : (split x).2 = (0,0,0,0,0,0) ↔
    ∃ a, x = fp a := by
  obtain ⟨u,v,a,b,c,d,e⟩ := x
  simp [split,fp]
  intro _ _
  constructor
  · rintro ⟨hb,hc,hd,he⟩
    exact ⟨ by linarith,by linarith,by linarith,he⟩
  · rintro ⟨hb,hc,hd,he⟩
    exact ⟨ by linarith,by linarith,by linarith,he⟩

theorem wardSamples (u v a b c d e : ℝ)
    (p : u=0) (r : u+v=0)
    (x : 2*a+c+4*e=0) (y : a+b+c+d-3*e=0)
    (z : 2*b+d+2*e=0) (h : 2*a+c-4*e=0) :
    (u,v,a,b,c,d,e) = fp a := by
  have ee : e=0 := by linarith
  unfold fp
  exact Prod.ext p (Prod.ext (by dsimp; linarith)
    (Prod.ext rfl (Prod.ext (by dsimp; linarith) (Prod.ext (by dsimp; linarith)
      (Prod.ext (by dsimp; linarith) ee)))))

-- External assignment of coordinates X never enters W, O or Z.
theorem relabel {I X : Type} (sum : (I → ℝ) → ℝ) (W P Q : I → ℝ)
    (C : X → ℝ) (defn : ∀ x, C x =
      sum (fun i => W i * P i * Q i) / sum W -
      (sum (fun i => W i * P i) / sum W) * (sum (fun i => W i * Q i) / sum W))
    (a b : X) : C a = C b := by rw [defn a,defn b]

theorem movingSource (q h dh r dr : ℝ) :
    (h+dh)*(r+dr)*q-h*r*q=(dh*r+h*dr+dh*dr)*q := by ring

theorem budget (a c o k m : ℕ) (h : 3*a+4*c+5*o+2*k+2*m=8)
    (evenR : (c+o)%2=0) (marks : k=2) :
    a=0 ∧ c=0 ∧ o=0 ∧ m=2 := by
  have ho : o = 0 := by omega
  subst o
  have hc : c = 0 := by omega
  subst c
  have ha : a ≤ 1 := by omega
  by_cases hh : a = 0 <;> omega

theorem hiddenClock (rate t s : ℝ) (h : s ≠ 0) : rate*s*(t/s)=rate*t := by
  rw [mul_assoc, mul_div_cancel₀ _ h]
#print axioms leftInverse
#print axioms rightInverse
#print axioms linearSplit
#print axioms codimensionSix
#print axioms wardSamples
#print axioms relabel
#print axioms movingSource
#print axioms budget
#print axioms hiddenClock
end Ward

namespace Fourth
-- Universal comparison for records identified with four ordinary real numbers.
theorem productBound (a b c d : ℝ) :
    4*(a*b*c*d) ≤ a^4+b^4+c^4+d^4 := by
  nlinarith only [sq_nonneg (a^2-b^2), sq_nonneg (c^2-d^2), sq_nonneg (a*b-c*d)]

theorem recordFailure (m u : ℝ) (hm : m ≥ 6000) (hu : u ≤ 1000)
    (ordinary : 4*m ≤ u) : False := by linarith

theorem mean (N sum : ℝ) (hN : 0 < N) (counts : sum = N) :
    75*8^4*sum/(48*N)=6400 := by
  apply (div_eq_iff (by linarith : (48:ℝ)*N ≠ 0)).mpr
  rw [counts]
  ring

theorem capacity (n k : ℕ) (hn : 1 ≤ n) (hk : 4*(n-1)+k=4*n) : k=4 := by omega
#print axioms productBound
#print axioms recordFailure
#print axioms mean
#print axioms capacity
end Fourth
