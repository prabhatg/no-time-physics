import Std
namespace Routing

/- LAW-0045. Integer mass units with a common normalization N. U and V
   count linked and substituted damaged histories. Responses supplied by
   the six-spin reader with W AFTER classification, as checked in LAW-0044.
   h = 160 N H0, j = 1280 N J0 and f = 160 N F0, before line losses.
   H0 is the D-label rate, J0 its coincidence with a singlet, and F0 the
   total false-label rate. Only substituted damage makes errors, split
   equally between I and S. All three rates use the same admitted population.
   Spin physics, the depolarization law and the routing model are inputs. -/

def massH (U V : Int) := 12*U + 9*V
def massJ (U V : Int) := 6*U + 9*V
def massF (V : Int) := 18*V

theorem pristine (U V : Int) :
    4*massJ U V - 2*massH U V = massF V := by
  unfold massJ massH massF
  omega

-- Visibility k/n with n positive. Replacing the reference by a mixed
-- half contributes H0/4 to J, i.e. 2*h in units of 1/(1280 N).
def noisy (n k h j : Int) := k*j + (n-k)*(2*h)
def numerator (n k h j : Int) := 4*noisy n k h j - (8*n - 6*k)*h

theorem calibrated (n k h j : Int) :
    numerator n k h j = k*(4*j - 2*h) := by
  unfold numerator noisy
  rw [Int.sub_mul n k, Int.mul_left_comm n 2 h, Int.mul_left_comm k 2 h,
      Int.sub_mul (8*n) (6*k), Int.mul_assoc 8 n h, Int.mul_assoc 6 k h,
      Int.mul_sub k, Int.mul_left_comm k 4 j, Int.mul_left_comm k 2 h]
  omega

-- Physical line retentions a/m, b/m, c/m for I,S,D (m>0).
-- est and actual are scaled by 320 N m k, so require k>0 to compare.
def est (U V n k c : Int) :=
  (2*c)*numerator n k (massH U V) (massJ U V)
def actual (V k a b : Int) := (a+b)*(k*massF V)

theorem residual (U V n k a b c : Int) :
    est U V n k c - actual V k a b = (2*c-(a+b))*(k*massF V) := by
  unfold est actual
  rw [calibrated, pristine, Int.sub_mul]

theorem exact_iff (U V n k a b c : Int) (hk : 0 < k) :
    est U V n k c = actual V k a b ↔ V = 0 ∨ 2*c = a+b := by
  have h := residual U V n k a b c
  have aux : (2*c-(a+b))*(k*massF V) = 0 ↔ V = 0 ∨ 2*c = a+b := by
    rw [Int.mul_eq_zero, Int.mul_eq_zero]
    unfold massF
    omega
  omega

-- Three equiprobable cyclic wirings, independent of truth, label and
-- line failure. Each sum has denominator 3m. A label-aware fault can
-- violate this premise even if the physical lines are permuted.
theorem cyclic (U V n k a b c : Int) (hk : 0 < k) :
    est U V n k (c+a+b) = actual V k (a+b+c) (b+c+a) := by
  rw [exact_iff U V n k _ _ _ hk]
  omega

theorem unequal_loss (U V n k a b c : Int) (hk : 0 < k)
    (hv : 0 < V) (h : 2*c ≠ a+b) :
    est U V n k c ≠ actual V k a b := by
  intro he
  have h' := (exact_iff U V n k a b c hk).mp he
  omega

-- When k=0 the numerator vanishes even for a nonzero true error.
theorem no_visibility (n h j : Int) :
    noisy n 0 h j = n*(2*h) ∧ numerator n 0 h j = 0 := by
  rw [calibrated]
  unfold noisy
  simp

-- N=12, m=21, n=1, k=0. The other two populations each have size 4
-- in the first example and 3 in the second. The I,S,D label rates all
-- match at 1/40, their singlet coincidences at 1/160. Uniform retention
-- is unknown. True retained wrong masses are 0 and 864/(160*12*21).
theorem flat_alias :
    21*massH 4 0 = 16*massH 3 3 ∧
    21*(12*4+9*0) = (16:Int)*(12*3+9*3) ∧
    21*noisy 1 0 (massH 4 0) (massJ 4 0) =
      16*noisy 1 0 (massH 3 3) (massJ 3 3) ∧
    21*massF 0 = 0 ∧ 16*massF 3 = 864 := by decide
end Routing
