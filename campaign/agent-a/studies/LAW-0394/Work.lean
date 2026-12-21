import Mathlib
set_option maxHeartbeats 3000000
set_option maxRecDepth 4096
namespace L394

-- Code alphabet. Recovering from any two rows is a bijection on nine words.
def erase (j s r : Fin 3) : Fin 3 × Fin 3 :=
  if j = 0 then (r+s,r+2*s) else if j = 1 then (r,r+2*s) else (r,r+s)

theorem decode : ∀ j s r t u : Fin 3,
    erase j s r = erase j t u → s=t ∧ r=u := by decide

-- i of the three labelled records are selected, x denotes center side.
def leaves (i : ℕ) (x : Bool) := if x then 3-i else i
def cost (i j : ℕ) (x y : Bool) :=
  leaves i x + leaves j y + (if x=y then 0 else 1)
def cut (i j : ℕ) :=
  min (min (cost i j false false) (cost i j false true))
      (min (cost i j true false) (cost i j true true))
def mixed (i : ℕ) := if i=1 ∨ i=2 then 1 else 0
def exponent (i j : ℕ) :=
  mixed i + mixed j + (if (i≥2 ↔ j≥2) then 0 else 1)

theorem minCut : ∀ i j : Fin 4, cut i.val j.val = exponent i.val j.val := by
  decide

theorem weightedCut (i j : ℕ) (hi : i ≤ 3) (hj : j ≤ 3)
    (w h : ℕ) (hw : h ≤ w) (x y : Bool) :
    (mixed i + mixed j)*w + (if (i≥2 ↔ j≥2) then 0 else h) ≤
    (leaves i x + leaves j y)*w + (if x=y then 0 else h) := by
  interval_cases i <;> interval_cases j <;> cases x <;> cases y <;>
    norm_num [mixed,leaves] <;> omega

theorem capacity (d a b : ℕ) : d^(a+b)=d^a*d^b := pow_add d a b

theorem triple : cut 2 0 + cut 2 0 - cut 1 0 - cut 3 0=2 ∧
    cut 1 1 + cut 2 0 - cut 1 0 - cut 2 1=0 := by decide

theorem charge (s r : Fin 3) : (r+s)-r=s := by
  simp

theorem species (x W : ℝ) (h : 24*Real.pi*x=W) :
    2*Real.pi*x=W/12 := by linarith

theorem saturation (c : ℝ) (hp : 0 ≤ c) (h : c^2=1) : c=1 := by
  nlinarith

theorem freedom (q x : ℝ) (hx : 0 < x) (hq : 0 < q) (hb : q < 1) :
    0 < q*x ∧ q*x < x := by
  exact ⟨by positivity, by nlinarith⟩

abbrev word (x : Fin 3 × Fin 3 × Fin 3 × Fin 3) :=
  x.2.2.1=x.1+x.2.1 ∧ x.2.2.2=x.1-x.2.1
abbrev other (x : Fin 3 × Fin 3 × Fin 3 × Fin 3) :=
  x.2.2.1=x.2.1-x.1 ∧ x.2.2.2=x.1+x.2.1
theorem intersection (a b c d : Fin 3) (h : word (a,b,c,d))
    (g : other (a,b,c,d)) : (a,b,c,d)=(0,0,0,0) := by
  revert a b c d
  simp only [word,other]
  decide

theorem connectivity : ∀ a : Fin 5, ∀ b : Fin 4,
    a.val+b.val>0 → a.val+b.val<7 →
    3 ≤ a.val*(3-b.val)+(4-a.val)*b.val := by decide

#print axioms intersection
#print axioms connectivity
#print axioms decode
#print axioms minCut
#print axioms weightedCut
#print axioms capacity
#print axioms triple
#print axioms charge
#print axioms species
#print axioms saturation
#print axioms freedom
end L394
