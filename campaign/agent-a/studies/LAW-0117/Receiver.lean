import Std
namespace Receiver

-- The hidden input can be an entire physical history. The output can be any record type.
theorem collision {H R : Type} (f : H → R) (g : H → Bool) (a b : H)
    (eq : f a = f b) (opp : g a ≠ g b) :
    ¬ ∃ d : R → Bool, ∀ h, d (f h) = g h := by
  rintro ⟨d,hd⟩
  apply opp
  rw [← hd a, ← hd b, eq]

theorem postprocess {H R S : Type} (f : H → R) (k : R → S) (a b : H)
    (eq : f a = f b) : (k ∘ f) a = (k ∘ f) b := congrArg k eq

-- Shared random tape for two indistinguishable trials with opposite binary labels.
def sc (want : Bool) (bs : List Bool) :=
  (bs.map (fun b => if b = want then 1 else 0 : Bool → Nat)).sum
theorem randomTape (bs : List Bool) : sc true bs + sc false bs = bs.length := by
  induction bs with
  | nil => rfl
  | cons a bs ih =>
    unfold sc at *
    cases a <;> simp at * <;> omega

-- An interval alias cannot join counts with separation greater than twice the error.
def near (e x z : Int) := x-e ≤ z ∧ z ≤ x+e
theorem overlap (e x y : Int) (he : 0 ≤ e) :
    (∃ z, near e x z ∧ near e y z) ↔ (x-y ≤ 2*e ∧ y-x ≤ 2*e) := by
  constructor
  · rintro ⟨z,⟨a,b⟩,⟨c,d⟩⟩
    omega
  · intro h
    refine ⟨max (x-e) (y-e), ?_⟩
    unfold near
    omega

theorem disjoint (a b c d x y : Int)
    (gap : a-c ≥ 153 ∨ c-a ≥ 153 ∨ b-d ≥ 153 ∨ d-b ≥ 153)
    (u : near 76 a x ∧ near 76 b y) (v : near 76 c x ∧ near 76 d y) : False := by
  unfold near at *
  omega

theorem witness : near 77 21258 21334 ∧ near 77 21411 21334 := by unfold near; omega

-- Refining a polygon along a straight edge adds zero signed area.
abbrev Pt := Int × Int
def edge (p q : Pt) := p.1*q.2 - p.2*q.1
theorem subdivide (p q r : Pt)
    (line : (q.1-p.1)*(r.2-p.2)=(q.2-p.2)*(r.1-p.1)) :
    edge p q + edge q r = edge p r := by
  simp only [Int.sub_mul,Int.mul_sub,Int.mul_comm q.1 p.2,Int.mul_comm q.2 p.1,
    Int.mul_comm p.2 p.1] at line
  unfold edge
  omega

theorem flip (p q : Pt) : edge p.swap q.swap = -edge p q := by
  simp only [edge,Prod.swap]
  omega

def tally (es : List (Pt × Pt)) := (es.map fun a => edge a.1 a.2).sum
theorem reverseArms (es : List (Pt × Pt)) :
    tally (es.map fun a => (a.1.swap,a.2.swap)) = -tally es := by
  induction es with
  | nil => rfl
  | cons p es ih =>
    unfold tally at *
    simp only [List.map_cons,List.sum_cons,flip]
    omega

-- Exact integer algebra for opposing targets, kinetic work and field transport.
theorem quietPair (k x d : Int) : k*(x-d)+k*(-x+d)=0 := by
  rw [← Int.mul_add,show x-d+(-x+d)=0 by omega,Int.mul_zero]

theorem quadratic (x a : Int) : (x+a)*(x+a)-x*x = a*(2*x+a) := by
  simp only [Int.mul_add,Int.add_mul,Int.mul_comm x a,Int.mul_assoc,Int.mul_left_comm a 2]
  omega

theorem recoilWork (a b u w f : Int) (relation : b = a-u*w*a) :
    b*f + u*w*(a*f) = a*f := by
  rw [relation,Int.sub_mul,Int.mul_assoc (u*w)]
  omega

theorem stepLedger (m b l o dm db dl do' : Int) (h : dm+db+dl+do'=0) :
    (m+dm)+(b+db)+(l+dl)+(o+do') = m+b+l+o := by omega

structure Exchange where
  body : Int
  light : Int
  lines : Int
  outflow : Int
  balance : body+light+lines+outflow=0

theorem complete (xs : List Exchange) :
    (xs.map Exchange.body).sum + (xs.map Exchange.light).sum +
    (xs.map Exchange.lines).sum = -(xs.map Exchange.outflow).sum := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have h := x.balance
    simp only [List.map_cons,List.sum_cons]
    omega

#print axioms collision
#print axioms postprocess
#print axioms randomTape
#print axioms overlap
#print axioms disjoint
#print axioms witness
#print axioms subdivide
#print axioms flip
#print axioms reverseArms
#print axioms quietPair
#print axioms quadratic
#print axioms recoilWork
#print axioms stepLedger
#print axioms complete
end Receiver
