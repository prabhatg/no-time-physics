import Std
namespace Source

-- A discrete shell made of equal proper increments, with a fixed decrement 2k
-- in marginal assembly cost. No calculus or continuum is assumed.
def gain (v k n : Int) := v*n - k*(n*n)

theorem subdivision (v k x y : Int) :
    gain v k (x+y) = gain v k x + gain (v-2*(k*x)) k y := by
  unfold gain
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_assoc, Int.mul_comm y x]
  omega

theorem step (v k n : Int) :
    gain v k (n+1) = gain v k n + (v-2*(k*n)-k) := by
  rw [subdivision]
  simp [gain]

theorem unique (v k : Int) (F : Nat → Int) (zero : F 0=0)
    (next : ∀ n, F (n+1)=F n+(v-2*(k*(n:Int))-k)) (n : Nat) :
    F n = gain v k n := by
  induction n with
  | zero => simp [zero,gain]
  | succ n ih => rw [next,ih, Int.natCast_succ,step]

-- Twice the change in mass times R is the loss of squared radius times lapse.
theorem junction (r u : Int) :
    r*r-(r-u)*(r-u)=2*(r*u)-u*u := by
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_comm u r]
  omega

theorem cross (s e f : Int) :
    gain s 1 (e+f)-gain s 1 e-gain s 1 f= -(2*(e*f)) := by
  unfold gain
  simp only [Int.add_mul,Int.mul_add,Int.mul_comm f e,Int.one_mul]
  omega

-- Propagation through any finite sequence of outer layers. W is the observable
-- response (tangent) type. An equality at one interface is assumed, not derived here.
variable {L W : Type}
def carry (f : L → W → W) (w : W) (layers : List L) :=
  layers.foldl (fun z i => f i z) w

theorem propagate (f g : L → W → W) (agree : ∀ i w, f i w=g i w)
    (w : W) (xs : List L) : carry f w xs = carry g w xs := by
  have h : f=g := funext (fun i => funext (agree i))
  rw [h]

theorem cascade (f : L → W → W) (w : W) (xs ys : List L) :
    carry f w (xs++ys)=carry f (carry f w xs) ys := by
  simp [carry,List.foldl_append]

-- Independent proof for a table of strictly positive response factors.
theorem attenuate (k : Nat → Nat) (pos : ∀ j, k j>0)
    (x y : Nat → Nat) (start : x 0 < y 0)
    (hx : ∀ j, x (j+1)=k j*x j) (hy : ∀ j, y (j+1)=k j*y j)
    (n : Nat) : x n < y n := by
  induction n with
  | zero => exact start
  | succ j ih =>
    rw [hx,hy]
    exact Nat.mul_lt_mul_of_pos_left ih (pos j)

theorem cycle (a b c d : Int) : (b-a)+(c-b)+(d-c)+(a-d)=0 := by omega

theorem flight (a b m : Int) :
    a+(b-a)+(m-b)=m := by omega

theorem boundedPacket (inside outside lo hi : Int)
    (h1 : lo ≤ inside) (h2 : inside ≤ outside) (h3 : outside ≤ hi) :
    0 ≤ outside-inside ∧ outside-inside ≤ hi-lo := by omega

-- A duration budget is the sum of the per-cell traversal costs, in integer ticks.
theorem duration (u v : Nat → Int) (h : ∀ j, v (j+1)-v j ≤ u (j+1)-u j)
    (n : Nat) : v n-v 0 ≤ u n-u 0 := by
  induction n with
  | zero => omega
  | succ j ih => have := h j; omega

theorem stressLimit (E p f : Int) (pos : 0 ≤ f) (dom : -E ≤ p ∧ p ≤ E) :
    (-E ≤ p-f ∧ p-f ≤ E) ↔ f ≤ E+p := by omega

theorem splitLoss (x e d h r : Int) :
    (r-x)+(x-e-d)+(e-r-h)+d+h=0 := by omega

theorem coherenceTest (a b c d : Int) :
    d-c-b+a=0 ↔ ∃ p q : Int, b=a+p ∧ c=a+q ∧ d=a+p+q := by
  constructor
  · intro h
    exact ⟨b-a,c-a,by omega⟩
  · rintro ⟨p,q,h⟩; omega

theorem localReference (a b : Int) : b-b-a+a=0 := by omega

theorem constantReadout {A B : Type} (sensor : A → B) (x y : A) (h : x=y) :
    sensor x=sensor y := congrArg sensor h

#print axioms subdivision
#print axioms step
#print axioms unique
#print axioms junction
#print axioms cross
#print axioms propagate
#print axioms cascade
#print axioms attenuate
#print axioms cycle
#print axioms flight
#print axioms boundedPacket
#print axioms duration
#print axioms stressLimit
#print axioms splitLoss
#print axioms coherenceTest
#print axioms localReference
#print axioms constantReadout
end Source
