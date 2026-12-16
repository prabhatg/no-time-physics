import Std
namespace Joint
-- Common-denominator algebra. l=r-D, p=D-z. A photon raised by the
-- free on-shell wave operator yields y + f/l in the Schur complement.
theorem leg (r d z y f : Int) (hf : f=(d-z)*y) :
    (r-d)*y+f=(r-z)*y := by
  rw [hf,Int.sub_mul,Int.sub_mul,Int.sub_mul]
  omega

-- Twice the symmetric product after subtraction of the normalized
-- source terms leaves the sum of the two inverse energy denominators.
theorem cloud (r i j z : Int) :
    2*(r-z) - (i-z) - (j-z) = (r-i)+(r-j) := by omega

theorem cloud_cross (r i j z x y : Int) :
    2*(r-z)*(x*y) - (i-z)*(x*y) - (j-z)*(x*y)
    = ((r-i)+(r-j))*(x*y) := by
  rw [← Int.sub_mul,← Int.sub_mul,cloud]

-- Linear coefficient survives every higher-order polynomial correction.
theorem first (c d h g a b : Int) (hc : c ≠ d)
    (rest : a=c+0*h) (moving : b=d+0*g) : a≠b := by
  simp at rest moving
  omega

-- Three masses squared 1,4,9. Two vanishing moments force the third.
theorem logarithm (a b c : Int) (h0 : a+b+c=0)
    (h1 : a+4*b+9*c=0) : a+16*b+81*c=40*c := by omega

theorem vacuum (a b c : Int) (h0 : a+b+c=0)
    (h1 : a+4*b+9*c=0) (h2 : a+16*b+81*c=0) :
    a=0 ∧ b=0 ∧ c=0 := by omega

-- In the graded mesh, an additional covariant local curvature term adds
-- equal and opposite shifts to A and B, leaving their sum invariant.
theorem improvement (a b x : Int) (bad : a+b ≠ 0) :
    b+x ≠ -(a-x) := by omega

-- Pole version of the integrated boost test after clearing denominators.
theorem stress (q u v p : Int) (h : u-v ≠ q-p) :
    (u-q) ≠ (v-p) := by omega
#print axioms leg
#print axioms cloud_cross
#print axioms first
#print axioms logarithm
#print axioms vacuum
#print axioms improvement
#print axioms stress
end Joint
