import Std

namespace Link

-- Gauge change of a path is an endpoint phase, for arbitrary length.
theorem endpoint (x y : Int) (l : List Int) :
    let b := l.foldl (fun z t => (z.1+(t-z.2),t)) (0,x)
    b.1+(y-b.2) = y-x := by
  have step : ∀ (p : List Int) (u v : Int),
      let b := p.foldl (fun z t => (z.1+(t-z.2),t)) (u,v)
      b.1+(y-b.2) = u+(y-v) := by
    intro p
    induction p with
    | nil => intros; rfl
    | cons j rest ih =>
      intro u v
      simp only [List.foldl_cons]
      have h := ih (u+(j-v)) j
      simp only at h
      omega
  exact (step l 0 x).trans (Int.zero_add _)

-- Similarity of the entire static operator, including any functions
-- represented by powers and linear combinations.
theorem conjugation {R : Type} [Mul R] [OfNat R 1]
    (assoc : ∀ a b c : R, a*b*c=a*(b*c))
    (leftId : ∀ a : R, 1*a=a) (q r : R) (inv : q*r=1)
    (x y : R) : r*x*q*(r*y*q)=r*(x*y)*q := by
  simp only [assoc]
  rw [←assoc q r, inv, leftId]

-- A nonzero k-weight in the delayed Gaussian strictly resolves
-- two different ordered phase readings. Integer ticks can be scaled.
theorem contrast (base k s t : Int) (hk : 0 < k) (h : s < t) :
    base+k*s < base+k*t := by
  have z := Int.mul_lt_mul_of_pos_left h hk
  omega

-- Kernel of the first two wave readings in the quadratic family.
theorem two (a b c : Int) (h4 : a-4*b+16*c=0)
    (h8 : a-8*b+64*c=0) : a=32*c ∧ b=12*c := by omega

-- Clearing common denominators covers rational coefficients.
theorem three (a b c : Int) (h4 : a-4*b+16*c=0)
    (h8 : a-8*b+64*c=0) (h6 : a-6*b+36*c=0) :
    a=0 ∧ b=0 ∧ c=0 := by omega

-- Signed energies in the crossed Ward numerator.
theorem plus (p r : Int) :
    (r-p)*(r+p)=r*r-p*p := by
  simp only [Int.sub_mul,Int.mul_add,Int.mul_comm p r]
  omega
theorem minus (p r : Int) :
    (r+p)*(r-p)=r*r-p*p := by rw [Int.mul_comm,plus]
#print axioms endpoint
#print axioms conjugation
#print axioms contrast
#print axioms two
#print axioms three
#print axioms plus
#print axioms minus
end Link
