import Std
namespace Transfer

/- LAW-0044. Equal normalizations N for the undamaged calibration arm
   and the damaged test arm, both at full load and B admission. Counts
   are probability masses scaled to clear denominators, not observations.
   x and y are the substituted masses in those two arms. C4 is four
   times the socket/reference singlet mass on the undamaged arm. D4 is
   the analogous mass on damage, with W measured before any classifier.
   F80 denotes 80 times the wrong-label mass on damage with W absent.
   A80 denotes 80 times the wrong-label mass for the auxiliary state
   with S4 and the socket in a singlet. W160 is 160 times the wrong-label
   mass after pooling both outcomes of a preceding W. J640 is 640 times
   the joint mass of W singlet and label S on damage.

   The spin states, singlet tests, G651 response coefficients and
   conditional collapse laws below are supplied. These proofs do not
   derive the preparation, device action, or measurement postulate. -/

-- At matrix coordinate (i,j), u,v,w,z are entries of rho, SWAP*rho,
-- rho*SWAP and SWAP*rho*SWAP. Apply separately to real and imaginary
-- parts. Four times the sum of the two unnormalized projected states
-- equals twice the sum of the original and the exchanged states.
theorem pool (u v w z : Int) :
    (u-v-w+z)+(u+v+w+z) = 2*(u+z) := by omega

-- Pooled singlet/triplet projection on the socket and R exchanges
-- them in half the mixture. On damage the partner of R is S4 in
-- BOTH routes. On the exchanged half the auxiliary wrong probabilities
-- are 3/40 for label I and zero for S. On the untouched half they sum
-- to zero if linked and to 9/80 if substituted. A joint W-singlet and
-- S label is absent when linked and has mass (1/4)*(9/160) otherwise.
def response (N x y C4 D4 F80 A80 W160 J640 : Int) : Prop :=
  0 < N ∧ 0 ≤ x ∧ x ≤ N ∧ 0 ≤ y ∧ y ≤ N ∧
  C4 = 4*(N-x) + x ∧ D4 = (N-y)+y ∧
  F80 = 9*y ∧ A80 = 6*(N-y) + 6*y ∧
  W160 = F80 + A80 ∧ J640 = 9*y

-- The prediction that substitutes the calibration fraction for the
-- damaged fraction, expressed in the same units as F80.
def forecast80 (N C4 : Int) : Int := 3*(4*N-C4)

variable {N x y C4 D4 F80 A80 W160 J640 : Int}

theorem error (h : response N x y C4 D4 F80 A80 W160 J640) :
    F80 - forecast80 N C4 = 9*(y-x) ∧
    (F80 = forecast80 N C4 ↔ x = y) := by
  unfold response at h
  unfold forecast80
  omega

theorem invert (h : response N x y C4 D4 F80 A80 W160 J640) :
    3*x = 4*N-C4 ∧ D4 = N ∧ 9*y = F80 ∧
    9*y = W160-6*N ∧ 9*y = J640 := by
  unfold response at h
  omega

-- Joint W and S gives the unprobed false mass under the supplied
-- conditional response, even when the control and damage rates differ.
theorem joint_inversion (h : response N x y C4 D4 F80 A80 W160 J640) :
    J640 = F80 ∧ W160 = 6*N+J640 := by
  unfold response at h
  omega

theorem crossover (h : response N x y C4 D4 F80 A80 W160 J640) :
    W160 - 2*F80 = 6*N-9*y ∧
    (W160 > 2*F80 ↔ 3*y < 2*N) ∧
    (W160 = 2*F80 ↔ 3*y = 2*N) ∧
    (W160 < 2*F80 ↔ 3*y > 2*N) := by
  unfold response at h
  omega

theorem bounds (h : response N x y C4 D4 F80 A80 W160 J640) :
    N ≤ C4 ∧ C4 ≤ 4*N ∧ 0 ≤ F80 ∧ F80 ≤ 9*N ∧
    6*N ≤ W160 ∧ W160 ≤ 15*N := by
  unfold response at h
  omega

-- Every y is possible for each fixed control x. In particular both
-- endpoints y=0 and y=N have identical C4 and D4.
theorem free_damage (hn : 0 < N) (hx : 0 ≤ x) (hx' : x ≤ N)
    (hy : 0 ≤ y) (hy' : y ≤ N) :
    response N x y (4*N-3*x) N (9*y) (6*N) (6*N+9*y) (9*y) := by
  unfold response
  omega

theorem sharp (hn : 0 < N) (hx : 0 ≤ x) (hx' : x ≤ N) :
    response N x 0 (4*N-3*x) N 0 (6*N) (6*N) 0 ∧
    response N x N (4*N-3*x) N (9*N) (6*N) (15*N) (9*N) := by
  unfold response
  omega

-- Identical control C4/(4N)=13/16 and damage singlet D4/(4N)=1/4.
-- Wrong-label probabilities 9/320 and 9/80, respectively.
theorem matched_control :
    response 4 1 1 13 4 9 24 33 9 ∧
    response 4 1 4 13 4 36 24 60 36 ∧
    forecast80 4 13 = 9 := by
  unfold response forecast80
  omega
end Transfer
