import Mathlib
namespace L477
noncomputable section

theorem tuned (V b e : ℝ) :
    1 + e*((1+b^2*V/(V-1))-1-b^2*V*1/(V-1)) = 1 := by ring

theorem freeMode (B D : ℝ) (hb : B = 1) (hd : D = 1) :
    1-(1:ℝ)+(1-B)+(1-D) = 0 := by rw [hb, hd]; norm_num

theorem noFloor (V e b : ℝ) (he : 0 < e) (hb : 0 < b) :
    ((1-1)*(1-1/V)/1 : ℝ) < e*b^2 := by
  simp only [sub_self, zero_mul, zero_div]
  positivity

theorem swapEnds (x y u v Y : ℝ) (h : Y = 0 ∨ Y = 1) :
    1/(1+x*(1-Y)-u*Y) + 1/(1+y*(1-Y)-v*Y) =
    1/(1+x*(1-Y)-v*Y) + 1/(1+y*(1-Y)-u*Y) := by
  rcases h with h | h <;> rw [h] <;> ring

theorem secant (l a b : ℝ) (ha : 0 < l+a) (hb : 0 < l+b) :
    1/(l+a)-1/(l+b)=(b-a)/((l+a)*(l+b)) := by
  have na := ne_of_gt ha
  have nb := ne_of_gt hb
  field_simp
  <;> ring

theorem psdBound (X Y Z : ℝ)
    (p : ∀ a b : ℝ, 0 ≤ X*a^2+2*Z*a*b+Y*b^2) :
    Z^2 ≤ X*Y := by
  have xx : 0 ≤ X := by simpa using p 1 0
  have yy : 0 ≤ Y := by simpa using p 0 1
  rcases xx.eq_or_lt with h | h
  · rw [← h] at p ⊢
    rcases yy.eq_or_lt with k | k
    · rw [← k] at p ⊢
      have hz : Z = 0 := by linarith [p 1 1, p 1 (-1)]
      rw [hz]
      norm_num
    · apply le_of_mul_le_mul_left _ k
      nlinarith only [p Y (-Z)]
  · apply le_of_mul_le_mul_left _ h
    nlinarith only [p (-Z) X]

theorem mixedBound {ι : Type} (s : Finset ι) (w g h : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i*g i*h i)^2 ≤
    (∑ i ∈ s, w i*(g i)^2)*(∑ i ∈ s, w i*(h i)^2) := by
  apply psdBound
  intro a b
  have p : 0 ≤ ∑ i ∈ s, w i*(g i*a+h i*b)^2 :=
    Finset.sum_nonneg fun i hi => mul_nonneg (hw i hi) (sq_nonneg _)
  refine le_of_le_of_eq p ?_
  simp only [Finset.mul_sum, Finset.sum_mul, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem pairGap (w t g h u v : ℝ) :
    (w*g^2+t*u^2)*(w*h^2+t*v^2)-(w*g*h+t*u*v)^2 =
    w*t*(g*v-u*h)^2 := by ring

theorem bothChannels (X Y Z T E O : ℝ) (h : E^2 ≤ X*Z) (k : O^2 ≤ Y*T)
    (hz : 0 < Z) (ht : 0 < T) : E^2/Z + O^2/T ≤ X+Y := by
  exact add_le_add ((div_le_iff₀ hz).2 h) ((div_le_iff₀ ht).2 k)

theorem fieldProjection (B C p q a r : ℝ) :
    ((a+r+B*p)+(a+r-B*p)+(a+r+C*q)+(a+r-C*q))/4=a+r := by ring

theorem circuit (m a vel d i L di r v f t : ℝ)
    (h1 : m*a = f-d*i-t) (h2 : L*di = d*vel-r*i-v) :
    m*a*vel+L*di*i+v*i+t*vel=f*vel-r*i^2 := by
  rw [h1,h2]
  ring

theorem oddCounter : (4/5:ℝ)^2 < (8/5:ℝ)^2 := by norm_num

end
end L477

#print axioms L477.tuned
#print axioms L477.freeMode
#print axioms L477.noFloor
#print axioms L477.swapEnds
#print axioms L477.secant
#print axioms L477.psdBound
#print axioms L477.mixedBound
#print axioms L477.pairGap
#print axioms L477.bothChannels
#print axioms L477.fieldProjection
#print axioms L477.circuit
#print axioms L477.oddCounter
