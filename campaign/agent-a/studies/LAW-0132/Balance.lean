import Std
namespace Balance

-- Work in energy tokens. Validity of every branch is a physical hypothesis.
def ok (s : Int) : Prop := 0≤s ∧ s≤15
inductive Walk (p : Int) : Int → List Int → Int → Prop where
  | done (s : Int) (h : ok s) : Walk p s [] s
  | step {s t h xs} : ok s → (h=0 ∨ h=1) → Walk p (s+p-8*h) xs t → Walk p s (h::xs) t

theorem telescope {p s t : Int} {xs : List Int} (w : Walk p s xs t) :
    ok s ∧ ok t ∧ t=s+xs.length*p-8*xs.sum := by
  induction w with
  | done s h => simp [h]
  | step hs _ _ ih =>
    refine ⟨hs,ih.2.1,?_⟩
    simp only [List.length_cons,List.sum_cons,Int.natCast_add,Int.natCast_one,
      Int.add_mul,Int.one_mul,Int.mul_add]; omega

theorem supply {p s t : Int} {xs : List Int} (w : Walk p s xs t)
    (n : xs.length=64) : 8*p-1≤xs.sum ∧ xs.sum≤8*p+1 := by
  have a := telescope w
  rw [n] at a
  unfold ok at a
  simp at a
  omega

theorem identify {p s t : Int} {xs : List Int} (w : Walk p s xs t)
    (n : xs.length=64) : (xs.sum+4)/8=p := by
  have := supply w n
  omega

theorem forecast {p s t u : Int} {xs ys : List Int}
    (a : Walk p s xs t) (b : Walk p t ys u)
    (m : xs.length=64) (n : ys.length=64) :
    let k:=8*((xs.sum+4)/8)
    k-1≤ys.sum ∧ ys.sum≤k+1 := by
  rw [identify a m]
  exact supply b n

theorem predicted {s t : Int} {xs : List Int} (w : Walk 5 s xs t) (n : xs.length=64) :
    39≤xs.sum ∧ xs.sum≤41 := by
  have := supply w n; omega

theorem tagged {s t : Int} {xs : List Int} (w : Walk 5 s xs t) (n : xs.length=64) :
    xs.sum=40+s/8-t/8 := by
  have a := telescope w
  rw [n] at a
  simp at a
  omega

theorem phase (s h : Int) : (s+5-8*h)%8=(s+5)%8 := by omega

theorem period (n : Int) : (5*n)%8=0 ↔ n%8=0 := by omega

theorem cost (s t h : Int) (eq : t=s+5-8*h) :
    159+6*s=129+48*h+6*t := by omega

theorem majority (s t : Int) (h : ok s) (k : ok t) (c : Int)
    (e : t=s+320-8*c) : c>32 := by unfold ok at h k; omega

theorem oneBit (s t k : Int) (_hs : ok s) (ht : ok t) (eq : t=s+320-8*k) :
    -1≤2*k-(79+2*(s/8)) ∧ 2*k-(79+2*(s/8))≤1 := by
  unfold ok at *; omega

theorem sharp (n d e : Int) (_p : d>0)
    (l : n-39*d≤e) (r : 41*d-n≤e) : e≥d := by omega

theorem half (n d e : Int) (_p : d>0)
    (l : n-39*d≤e) (r : 40*d-n≤e) : 2*e≥d := by omega

theorem branchSupport (s t n c : Int) (hs : ok s) (ht : ok t)
    (eq : t=s+40*n-8*c) : 5*n-1≤c ∧ c≤5*n+1 := by
  unfold ok at *; omega

theorem forced (s : Int) (a : ok s) :
    (ok (s+5) ↔ s≤10) ∧ (ok (s-3) ↔ s≥3) := by
  unfold ok at *; omega

theorem indistinguishable {α : Type} (f : α → Bool) (x y : α)
    (p : x=y) : f x=false → f y≠true := by intro h; rw [←p,h]; decide

theorem reverse (s t h : Int) (a : t=s+5-8*h) : 15-s=15-t+5-8*h := by omega

#print axioms telescope
#print axioms supply
#print axioms identify
#print axioms forecast
#print axioms predicted
#print axioms tagged
#print axioms phase
#print axioms period
#print axioms cost
#print axioms majority
#print axioms oneBit
#print axioms sharp
#print axioms half
#print axioms branchSupport
#print axioms forced
#print axioms indistinguishable
#print axioms reverse
end Balance
