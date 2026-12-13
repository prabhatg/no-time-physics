import Std
open Std.Internal
namespace Modes
set_option maxHeartbeats 4000000
-- Use physical y_s per stack brane. W may already contain N.
def probe (d w x y : Int) := d*x+w*(x-y)
def stack (v x y : Int) := v*(y-x)
theorem free (w v x : Int) : probe 0 w x x=0 ∧ stack v x x=0 := by simp [probe,stack]
theorem lifted (d w : Int) (h : d>0) : probe d w 1 1>0 := by simpa [probe] using h
theorem column (x y z : Int) (h : x+y=0) (k : y+z=0) :
    z=x ∧ y= -x := by omega
theorem relative (n v : Int) : probe 0 (n*v) n (-1)=n*((n+1)*v) ∧
    stack v n (-1)= -((n+1)*v) := by
  simp only [probe,stack,Int.zero_mul,Int.zero_add,
    Int.mul_assoc, Int.mul_comm,Int.mul_left_comm,Int.sub_mul,Int.mul_sub,
    Int.mul_neg,Int.mul_one,Int.one_mul,Int.add_mul,Int.mul_add,Int.neg_mul]
  <;> omega
theorem spectrum (a b r s : Int) (h : r+s=a+b) (p : r*s=a*b) :
    (r-s)*(r-s)=(a-b)*(a-b) := by
  have q := congrArg (fun x : Int => x*x) h
  dsimp at q
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_comm] at q ⊢
  omega
theorem signTest (hi lo a : Int) (h : lo<a) :
    (a-hi)*(a-lo)>0 ↔ a>hi := by
  constructor
  · intro k
    apply Classical.byContradiction
    intro hn
    have hh := Int.mul_nonpos_of_nonpos_of_nonneg (show a-hi≤0 by omega) (show 0≤a-lo by omega)
    omega
  · intro k
    exact Int.mul_pos (by omega) (by omega)
theorem shifted (d w v f : Int) :
    ((d+w+f)-(d+w))*((d+w+f)-v)-w*v = f*(d+w-v+f)-w*v := by
  rw [show d+w+f-(d+w)=f by omega,show d+w+f-v=d+w-v+f by omega]
theorem threshold (d n f : Int) :
    f*(d+8*(n-1)+f)-64*n=f*d-(8-f)*(f+8*n) := by
  simp only [Int.add_mul, Int.mul_add,Int.mul_sub,Int.sub_mul, Int.mul_one,
    Int.mul_left_comm,Int.mul_comm,Int.mul_assoc]
  omega
theorem discriminant (h n : Int) (hn : 0<n) : h*h+256*n>0 := by
  have : 0≤h*h := by
    by_cases ha : 0≤h
    · exact Int.mul_nonneg ha ha
    · have hh := Int.mul_nonneg (show 0≤ -h by omega) (show 0≤ -h by omega)
      simpa [Int.neg_mul,Int.mul_neg] using hh
  omega
theorem elastic (f : Int) (ha : 2≤f) (hb : f≤6) : 12≤f*(8-f) := by
  have h := Int.mul_nonneg (show 0≤f-2 by omega) (show 0≤6-f by omega)
  simp only [Int.sub_mul,Int.mul_sub] at h ⊢
  omega
theorem rate (u p : Int) (h : 8*u≤3*p) (v : 0<p) : 2*u<p := by omega
theorem scale (n d : Int) (h : 6*d=2*(6+8*n)) : 3*d=6+8*n := by omega
theorem noTuning (n x y : Int) (hx : 6*x=2*(6+8*n)) (hy : 6*y=2*(6+8*n)) :
    x=y := by omega
theorem thresholdOne : (6:Int)*(4+8*(1-1)+6)-64*1<0 ∧
    (6:Int)*(5+8*(1-1)+6)-64*1>0 := by decide
#print axioms free
#print axioms lifted
#print axioms column
#print axioms relative
#print axioms spectrum
#print axioms signTest
#print axioms shifted
#print axioms threshold
#print axioms discriminant
#print axioms elastic
#print axioms rate
#print axioms scale
#print axioms noTuning
#print axioms thresholdOne
end Modes
