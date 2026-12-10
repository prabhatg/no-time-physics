import Std
namespace Crossing

/- LAW-0046. Conditional means of identical local responses are a/m and
   b/m with m positive. For independent local preparations conditional
   on the switch states, the joint moment is the average of products.
   The common denominator below is 4*m*m, with fair binary switches. -/
def separate (a b : Int) := (a+b)*(a+b)
def paired (a b : Int) := 2*(a*a + b*b)

theorem gap (a b : Int) :
    paired a b - separate a b = (a-b)*(a-b) := by
  unfold paired separate
  rw [Int.add_mul, Int.mul_add a a b, Int.mul_add b a b,
      Int.sub_mul, Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  omega

-- Conditional score means -9/20 and 9/20. Scale 4*20*20 = 1600.
theorem signed :
    separate (-9) 9 = 0 ∧ paired (-9) 9 = 324 ∧
    (324 : Int)*400 = 81*1600 := by decide

-- Conditional singlet probabilities 4/4 and 1/4. Scale 4*4*4 = 64.
theorem singlets :
    separate 4 1 = 25 ∧ paired 4 1 = 34 ∧
    (34 : Int)*32 = 17*64 := by decide

/- A mixture has denominator n > 0 with s source units, d bank units and
   n-s-d independent units, all nonnegative. The polynomial identities
   hold for arbitrary integer weights. Inputs u,v indicate respectively
   whether the two specimens share a source and whether they share a bank.
   A pair from different groups has independent switches in that component.
   Moment scale is now 4*m*m*n. -/
def moment (a b n s d : Int) (u v : Bool) :=
  (n-s-d)*separate a b + s*(if u then paired a b else separate a b)
                       + d*(if v then paired a b else separate a b)

theorem decompose (a b n s d : Int) (u v : Bool) :
    moment a b n s d u v =
    n*separate a b + ((if u then s else 0)+(if v then d else 0))*((a-b)*(a-b)) := by
  rw [← gap]
  unfold moment
  cases u <;> cases v <;> simp only [if_true, Bool.false_eq_true, if_false,
    Int.add_mul, Int.sub_mul, Int.mul_sub, Int.zero_mul] <;> omega

theorem informative (a b n s d p q : Int) (u v : Bool) (h : a ≠ b) :
    moment a b n s d u v = moment a b n p q u v ↔
    (if u then s else 0)+(if v then d else 0) =
    (if u then p else 0)+(if v then q else 0) := by
  rw [decompose, decompose]
  have nz : (a-b)*(a-b) ≠ 0 := by rw [Ne, Int.mul_eq_zero]; omega
  have cancel (x y : Int) :
      x*((a-b)*(a-b)) = y*((a-b)*(a-b)) ↔ x = y := by
    have test : (x-y)*((a-b)*(a-b)) = 0 ↔ x = y := by
      rw [Int.mul_eq_zero]
      omega
    rw [Int.sub_mul] at test
    omega
  have eq := cancel ((if u then s else 0)+(if v then d else 0))
                    ((if u then p else 0)+(if v then q else 0))
  omega

theorem straight_iff (a b n s d p q : Int) (h : a ≠ b) :
    moment a b n s d true true = moment a b n p q true true ↔ s+d = p+q := by
  exact informative a b n s d p q true true h

theorem crossed_iff (a b n s d p q : Int) (h : a ≠ b) :
    (moment a b n s d true false = moment a b n p q true false ∧
     moment a b n s d false true = moment a b n p q false true) ↔
    s = p ∧ d = q := by
  rw [informative _ _ _ _ _ _ _ _ _ h, informative _ _ _ _ _ _ _ _ _ h]
  simp

theorem flat (a n s d p q : Int) (u v : Bool) :
    moment a a n s d u v = moment a a n p q u v := by
  rw [decompose, decompose]
  simp

-- A bank with a common table of fair bits keyed by source tag can
-- group by u instead of v. Its own physical position is unidentifiable.
theorem source_tag (a b n : Int) (u v : Bool) :
    moment a b n n 0 u v = moment a b n 0 n u u := by
  unfold moment
  simp
end Crossing
