import Std
namespace Spectrum
-- Scalar integer identities and homogeneous bounds in cleared units.
def W (u v : Nat → Int) (j : Nat) := u j * v (j+1) - u (j+1) * v j

theorem flux (u v : Nat → Int) (a b : Int) (j : Nat)
    (hu : u (j+2) = a*u (j+1) - u j)
    (hv : v (j+2) = b*v (j+1) - v j) :
    W u v (j+1) - W u v j = (b-a)*(u (j+1)*v (j+1)) := by
  unfold W
  rw [hu,hv,Int.mul_sub,Int.sub_mul,Int.sub_mul,Int.mul_assoc a,
     ← Int.mul_assoc,Int.mul_comm (u (j+1)) b,Int.mul_assoc b]
  omega

def acc (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => acc f n + f n

theorem telescope (w f : Nat → Int) (h : ∀ j, w (j+1)-w j = f j) (n : Nat) :
    acc f n = w n - w 0 := by
  induction n with
  | zero => simp [acc]
  | succ n ih => rw [acc,ih,← h]; omega

theorem endpoint (u v : Nat → Int) (a b : Int)
    (hu : ∀ j, u (j+2) = a*u (j+1) - u j)
    (hv : ∀ j, v (j+2) = b*v (j+1) - v j)
    (n : Nat) (x : u (n+1)=0) (y : v (n+1)=0) :
    acc (fun j => (b-a)*(u (j+1)*v (j+1))) n = -W u v 0 := by
  rw [telescope (W u v) _ (fun j => flux u v a b j (hu j) (hv j))]
  simp [W,x,y]

theorem sumBound (f g : Nat → Int) (h : ∀ i, f i ≤ g i) (n : Nat) :
    acc f n ≤ acc g n := by
  induction n with
  | zero => simp [acc]
  | succ n ih => rw [acc,acc]; exact Int.add_le_add ih (h n)

theorem tail (nD ND D Y : Int) (d : 0≤D) (size : 11*D≤nD) (len : 3*nD+2*D≤ND)
    (bound : 3*ND-22*D≤12*Y) : 5*nD≤8*Y := by omega
theorem whole (nD D X : Int) (d : 0≤D) (size : 11*D≤nD)
    (bound : 24*X≤126*nD+181*D) : X≤6*nD := by omega
theorem project (nD X Y : Int) (a : X≤6*nD) (b : 5*nD≤8*Y) :
    5*X≤48*Y := by omega
theorem moment (total low high moment2 : Int) (norm : total=low+high)
    (mass : 49*high≤25*moment2) (launch : moment2=total) :
    24*total≤49*low := by omega
theorem pinched (total low Y : Int) (a : 24*total≤49*low) (b : 5*low≤48*Y) :
    5*total≤98*Y := by omega

theorem residual (X Y Z err : Int) (nonneg : 0≤Z) (pos : 0≤err) (tailB : 237*Z≤300*Y+4000*err)
    (normB : 2*X≤5*Z+42*err) : 5*X≤16*Y+320*err := by
  omega

theorem window (low err Y unit : Int) (pos : 0<unit) (e : 1000*err≤101*unit)
    (l : 69*unit≤100*low) (q : 5*low≤16*Y+5*err) : 9*unit<50*Y := by omega

theorem ordinary (Y unit meanScaled : Int) (p : 0<unit) (l : 9*unit<50*Y)
    (a : Y*Y≤2*meanScaled) : unit*unit<64*meanScaled := by
  have := Int.mul_nonneg (show 0≤unit by omega) (show 0≤unit by omega)
  have b := Int.mul_lt_mul_of_pos_right l (show 0<9*unit by omega)
  have c := Int.mul_lt_mul_of_pos_left l (show 0<50*Y by omega)
  rw [Int.mul_assoc 9,Int.mul_left_comm unit 9,Int.mul_assoc 50,Int.mul_left_comm Y 9] at b
  rw [Int.mul_assoc 50,Int.mul_left_comm Y 9,Int.mul_assoc 50,Int.mul_left_comm Y 50] at c
  omega
end Spectrum
#print axioms Spectrum.flux
#print axioms Spectrum.telescope
#print axioms Spectrum.endpoint
#print axioms Spectrum.sumBound
#print axioms Spectrum.tail
#print axioms Spectrum.whole
#print axioms Spectrum.project
#print axioms Spectrum.moment
#print axioms Spectrum.pinched
#print axioms Spectrum.residual
#print axioms Spectrum.window
#print axioms Spectrum.ordinary
