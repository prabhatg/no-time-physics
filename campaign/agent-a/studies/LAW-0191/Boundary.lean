import Std
namespace Boundary
set_option maxHeartbeats 9000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))
theorem resolvent (d a m : Int) (h : d-a=m*a*d) : a*d-a*a=m*a*a*d := by
 have e : a*d-a*a=a*(d-a) := by poly
 rw [e,h]
 poly
theorem lineSplit (d a v : Int) (h : (d-a)*(d-a) ≤ v*v) :
 d*d ≤ 2*a*d+v*v := by
 have e : (d-a)*(d-a)=d*d+a*a-2*a*d := by poly
 have f : 0 ≤ a*a := by
   rcases Int.le_total 0 a with g|g
   · exact Int.mul_nonneg g g
   · have p := Int.mul_nonneg (show 0 ≤ -a by omega) (show 0 ≤ -a by omega)
     rw [Int.neg_mul_neg] at p
     exact p
 omega
theorem halfLag (t u v : Nat) (h : t ≤ u+v) :
    (t+1)/2 ≤ u ∨ (t+1)/2 ≤ v := by omega
abbrev Site := Nat × Nat
def mass : List Site → Nat
 | [] => 0
 | (x,y)::ps => x+y+mass ps
def conv : List Site → Nat
 | [] => 0
 | (x,y)::ps => x*y+conv ps
theorem splitSum (k : Nat) (l : List Site)
    (h : ∀ p ∈ l, p.1 ≤ k ∨ p.2 ≤ k) : conv l ≤ k*mass l := by
 induction l with
 | nil => simp [mass,conv]
 | cons p ps ih =>
    obtain ⟨x,y⟩ := p
    have a := ih (fun p hp => h p (List.mem_cons_of_mem _ hp))
    have b : x*y ≤ k*(x+y) := by
      rcases h (x,y) (by simp) with hx|hy
      · exact Nat.mul_le_mul hx (by omega)
      · rw [Nat.mul_comm x y]
        exact Nat.mul_le_mul hy (by omega)
    simp only [conv,mass,Nat.mul_add k (x+y)]
    exact Nat.add_le_add b a
theorem diagonal (s a f k v : Nat) (b : a ≤ k*(f+f))
    (g : s ≤ 2*a+v*f) : s ≤ 4*k*f+v*f := by
  rw [Nat.mul_add] at b
  rw [Nat.mul_assoc 4 k f]
  omega
theorem ratioStep (r s u v : Int) (h : r ≤ s) (g : 0 ≤ v) :
 (u*r-v)*s ≤ (u*s-v)*r := by
 have e : (u*s-v)*r-(u*r-v)*s=v*(s-r) := by poly
 have p := Int.mul_nonneg g (show 0 ≤ s-r by omega)
 omega
theorem weighted (w total c d : Nat) (l : w*d ≤ total) (b : total < c*d) :
 w < c := by
  apply Nat.lt_of_not_ge
  intro h
  have := Nat.mul_le_mul_right d h
  omega
end Boundary

namespace Spectral
-- Quadratic forms reduced to a nonnegative diagonal and a bounded step.
def total : List (Nat × Nat) → Nat
 | [] => 0
 | (w,_)::tail => w + total tail
def correlation : List (Nat × Nat) → Nat
 | [] => 0
 | (w,r)::tail => w*r + correlation tail
theorem spectralFloor (m : Nat) (l : List (Nat × Nat))
 (h : ∀ p ∈ l, m ≤ p.2) : total l*m ≤ correlation l := by
 induction l with
 | nil => simp [total,correlation]
 | cons p ps ih =>
    obtain ⟨w,r⟩ := p
    have a := ih (fun p hp => h p (List.mem_cons_of_mem _ hp))
    simp only [total,correlation,Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left w (h (w,r) (by simp))) a
theorem exclude (m k : Nat) (l rest : List (Nat × Nat))
 (h : ∀ p ∈ l, m ≤ p.2) (c : correlation l + correlation rest < k*m) :
 total l < k := by
  have a := spectralFloor m l h
  exact Boundary.weighted _ _ _ m a (by omega)

theorem diskBlock (x y a b s slack : Int)
 (hs : 0 ≤ s)
 (ha : s*x*x+slack ≤ a) (hb : s*y*y+slack ≤ b)
 (hab : 0 ≤ slack) (h : 0 < slack ∨ s*(x-y)*(x-y)>0) :
 2*s*x*y < a+b := by
 have e : s*(x-y)*(x-y)=s*x*x+s*y*y-2*s*x*y := by poly
 have t : 0 ≤ (x-y)*(x-y) := by
   rcases Int.le_total 0 (x-y) with g|g
   · exact Int.mul_nonneg g g
   · have p := Int.mul_nonneg (show 0 ≤ -(x-y) by omega) (show 0 ≤ -(x-y) by omega)
     rw [Int.neg_mul_neg] at p
     exact p
 have p := Int.mul_nonneg hs t
 rw [← Int.mul_assoc] at p
 omega

-- One color family with 6Y charges on left handed fields including conjugates.
theorem anomalies :
  (6*1+3*(-4)+3*2+2*(-3)+6+0 : Int)=0 ∧
  (6*1^3+3*(-4)^3+3*2^3+2*(-3)^3+6^3+0 : Int)=0 ∧
  (2*1+(-4)+2 : Int)=0 ∧ (3*1+(-3) : Int)=0 ∧
  (2-1-1 : Int)=0 ∧ (3+1)%2=0 := by decide
end Spectral

namespace Match
-- q = twice log density budget, in cleared units. Applied after
-- the entropy inequality n * mean^2 <= log budget.
theorem low (n a b : Nat) (pos : 0 < n) (den : 0 < b)
    (budget : 16*n*a*a ≤ 6*n*b*b) : 4*a < 3*b := by
  have h : 16*a*a ≤ 6*b*b := by
    apply Nat.le_of_mul_le_mul_left _ pos
    simpa only [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc] using budget
  apply Nat.lt_of_not_ge
  intro bad
  have hh := Nat.mul_le_mul bad bad
  have t : 0 < b*b := Nat.mul_pos den den
  rw [Nat.mul_mul_mul_comm, Nat.mul_mul_mul_comm 4 a 4 a] at hh
  simp only [Nat.mul_assoc] at h
  omega
theorem high (a b : Nat) (den : 0 < b)
    (budget : 256*a ≤ 2*b+5*b+b/8) : 32*a < b := by omega
theorem twoTap (x d : Nat) (le : x ≤ d) : (d+x)*(d+x) ≤ (d+d)*(d+d) :=
  Nat.mul_le_mul (by omega) (by omega)
#print axioms low
#print axioms high
end Match
