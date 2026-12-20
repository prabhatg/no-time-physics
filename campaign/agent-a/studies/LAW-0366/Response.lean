import Mathlib
noncomputable section
namespace W366
variable {ι : Type} [Fintype ι]

theorem residual (w x k : ι → ℝ) (a : ℝ) :
 (∑ i, w i * (x i-a*k i)^2) = (∑ i, w i*x i^2) -
 2*a*(∑ i, w i*x i*k i) + a^2*(∑ i, w i*k i^2) := by
 rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_sub_distrib,← Finset.sum_add_distrib]
 apply Finset.sum_congr rfl
 intro i _
 ring

theorem residualMin (v b d x : ℝ) (hd : 0 < d) :
 v - 2*x*b + x^2*d - (v-b^2/d) = d*(x-b/d)^2 := by
 field_simp
 ring
theorem project (v b d : ℝ) (hd : 0 < d)
 (h : ∀ x : ℝ, 0 ≤ v-2*x*b+x^2*d) : 0 ≤ v-b^2/d := by
 have m := residualMin v b d (b/d) hd
 rw [sub_self] at m
 nlinarith [h (b/d)]
theorem addLinear (v a d b : ℝ) (hd : 0 < d) :
 v+2*a*b+a^2*d-(b+a*d)^2/d=v-b^2/d := by field_simp;ring
theorem reflect (a b d : ℝ) :
 (b+a*d)^2=b^2 ↔ a*d=0 ∨ a*d= -2*b := by
 have t : (b+a*d)^2-b^2=(a*d)*(a*d+2*b) := by ring
 rw [← sub_eq_zero,t,mul_eq_zero,add_eq_zero_iff_eq_neg,neg_mul]
theorem sameUniform (k x : ι → ℝ) (a : ℝ) (h : ∑ i,k i=0) :
 ∑ i,(x i+a*k i)=∑ i,x i := by
 rw [Finset.sum_add_distrib,← Finset.mul_sum,h,mul_zero,add_zero]

section
variable {A : Type} [Ring A]
theorem palindrome (X Y W Xs Ys : A) (p : W*X=Xs*W) (q : W*Y=Ys*W) :
 W*(X*Y*X) = Xs*Ys*Xs*W := by
 calc
  _ = W*X*Y*X := by simp only [mul_assoc]
  _ = Xs*(W*Y)*X := by rw [p,mul_assoc Xs W Y]
  _ = Xs*Ys*(W*X) := by rw [q]; simp only [mul_assoc]
  _ = _ := by rw [p];simp only [mul_assoc]
theorem step (P W : A) (f : ℕ → A) (h : f 0=0)
 (recurrence : ∀ n, f (n+1)=f n*P+(W-W*P)) (n : ℕ) :
 f n=W-W*P^n := by
 induction n with
 | zero => simp [h]
 | succ n ih =>
   rw [recurrence,ih,pow_succ,sub_mul,← mul_assoc]
   abel
end

theorem station (a da p dp : ℝ) (h : da*p+a*dp=da) : a*dp=da-da*p := by linarith
theorem FDT (v u g b : ℝ) :
 g * (-b*g*v-(-b*g*u))= -b*g^2*(v-u) := by ring
theorem conditional (x y w t : ℝ) (hw : 0 < w) :
 (x*w/t)*(y/w)=(y*w/t)*(x/w) := by
 by_cases h : t=0
 · simp [h]
 · field_simp
   ring
theorem lazy : (1:ℚ)/2* (1/2)+1/2*(1/2)=1/2 := by norm_num
theorem conservation (x a b y : ℝ) : (x-a+b)+(y-b+a)=x+y := by ring
theorem tilted (v c l : ℝ) :
 v-(v-c^2/l)=c^2/l := by ring
theorem linearZero (x l : ι → ℝ) (a : ℝ) (p : ∑ i, x i=1) (q : ∑ i,l i=1) :
 ∑ i,a*(x i-l i)=0 := by rw [← Finset.mul_sum,Finset.sum_sub_distrib,p,q]; ring
theorem mode (b k f t : ℝ) :
 b-(f+k*(1-t))=(b-f)-k+k*t := by ring
theorem switch (v w : ℝ) (hv : 0.029 < v) (hw : w < 0.005) :
 0.016-v<0 ∧ 0<0.016-w := by constructor <;> linarith
theorem safe (v t : ℝ) (hv : v<0.030) (ht : 0≤t) : 0<0.04-(v-t) := by linarith
theorem relax (b v x y : ℝ) (h : y≤x) : b-(v-x)≥b-(v-y) := by linarith
theorem spectral (x : ℝ) (h : 0≤x) (j : x≤1) (n : ℕ) : x^(n+1)≤x^n := by
 rw [pow_succ]
 exact mul_le_of_le_one_right (pow_nonneg h _) j
theorem angle (a b k : ℝ) (ha : 0≤a) (hb : 0≤b) (hk : 0≤k) :
 0≤a*b*k := by positivity
theorem longMode (V D x : ℝ) (h : 0<V) (g : 0<D) :
 V/(1+x^2/D)>0 := by positivity
theorem staticInstability (B d c : ℝ) (h : 0<d) :
 B-c^2/d>0 ↔ B*d>c^2 := by
 change 0 < B-c^2/d ↔ c^2 < B*d
 rw [sub_pos,div_lt_iff₀ h]
theorem schur (k d c x y : ℝ) (h : 0 < d) :
 k*x^2+2*c*x*y+d*y^2=(k-c^2/d)*x^2+d*(y+c*x/d)^2 := by
 field_simp
 ring
theorem passive (b x y : ℝ) (hy : 0<y) (hb : b<0) : b-x^2/y<0 :=
 sub_neg_of_lt (lt_of_lt_of_le hb (by positivity))
theorem inertia (w h d c b : ℝ) (p : 0<d) (q : d<h) :
 c^2/d+b < w-c^2/(h-d) ↔ c^2*h < d*(h-d)*(w-b) := by
 have f : 0<h-d := by linarith
 have u : c^2/d+c^2/(h-d)=c^2*h/(d*(h-d)) := by field_simp;ring
 rw [show (c^2/d+b < w-c^2/(h-d)) ↔ c^2/d+c^2/(h-d)<w-b by constructor <;> intro t <;> linarith,u]
 exact div_lt_iff₀ (by positivity)
   |>.trans (by rw [mul_comm (w-b)])
theorem secondRoot (a b c : ℝ) (h : a*b<c^2) : a*b-c^2<0 := by linarith
theorem support (x y t : ℤ) (h : -t≤x ∧ x≤t) (j : -1≤y ∧ y≤1) :
 -(t+1)≤x+y ∧ x+y≤t+1 := by omega
theorem overlap (x y : ℝ) : (x+y)^2-(x-y)^2=4*x*y := by ring
theorem success (d k : ℝ) (h : 0<d) (p : d*k=1) : k=1/d := by
 rw [eq_div_iff h.ne',mul_comm,p]
theorem duration (p x v : ℝ) (h : p*x=v) (q : 0<p) : x=v/p := by
 rw [eq_div_iff q.ne',mul_comm,h]
theorem clockScale (r s t : ℝ) (h : s ≠ 0) : (r/s)*(t*s)=r*t := by field_simp;ring
theorem phase (c s a b : ℝ) (h : c^2+s^2=1) :
 (a*c-b*s)^2+(a*s+b*c)^2=a^2+b^2 := by
 linear_combination (a^2+b^2)*h
theorem port (q p : ℝ) : q*p+q*(1-p)=q := by ring
theorem gain (g x y : ℝ) (h : g ≠ 0) : g*x=g*y ↔ x=y := mul_right_inj' h
theorem pressure (e p t : ℝ) : (e+p)*t-p*t=e*t := by ring
theorem work (x y f : ℝ) : f*y-f*x=f*(y-x) := by ring
theorem signed (a b : ℝ) (p : a>0) (q : b>0) : -(a*b)<0 := by have := mul_pos p q; linarith
theorem stableZero (x y : ℝ) : x-y=0 ↔ x=y := sub_eq_zero
theorem ppn (a : ℝ) : (1-a^2)/(1+a^2)-1= -2*a^2/(1+a^2) := by
 have : 0<1+a^2 := by positivity
 field_simp
 ring
theorem bd (a w : ℝ) (h : a^2*(2*w+3)=1) :
 (1-a^2)/(1+a^2)*(2+w) = 1+w := by
 have : 0<1+a^2 := by positivity
 field_simp
 nlinarith
open Real
def P (n : ℕ) (x : ℝ) := x^n/(n.factorial : ℝ)
def E : ℕ → ℝ → ℝ
 | 0 => fun _ => 0
 | n+1 => fun x => E n x + P n x
def T (n : ℕ) (x : ℝ) := exp x - E n x
theorem en (n : ℕ) (x : ℝ) : E (n+1) x=E n x+P n x := rfl
theorem recur (n : ℕ) (x : ℝ) :
 ((n:ℝ)+1)*P (n+1) x=x*P n x := by
 unfold P
 rw [Nat.factorial_succ,pow_succ]
 push_cast
 have hp : 0 < (n.factorial:ℝ) := by positivity
 field_simp; ring
theorem dp (n : ℕ) (x : ℝ) : HasDerivAt (P (n+1)) (P n x) x := by
 unfold P
 convert (hasDerivAt_pow (n+1) x).div_const (((n+1).factorial:ℝ)) using 1
 rw [Nat.factorial_succ,Nat.add_sub_cancel]
 push_cast
 have hp : 0 < (n.factorial:ℝ) := by positivity
 field_simp; ring
theorem de (n : ℕ) (x : ℝ) : HasDerivAt (E (n+1)) (E n x) x := by
 induction n with
 | zero => simpa [E,P] using (hasDerivAt_const x (1:ℝ))
 | succ n ih => exact ih.add (dp n x)
theorem dt (n : ℕ) (x : ℝ) : HasDerivAt (T (n+1)) (T n x) x :=
 (Real.hasDerivAt_exp x).sub (de n x)
theorem tz (n : ℕ) : T (n+1) 0=0 := by
 induction n with
 | zero => norm_num [T,E,P]
 | succ n ih => unfold T at *; rw [E];simp [P] at *;linarith
theorem inc {f d : ℝ → ℝ} (hf : ∀ x,HasDerivAt f (d x) x)
 (h : ∀ x,0<x → 0<d x) {x : ℝ} (hx : 0<x) : f 0 < f x := by
 obtain ⟨c,hc,ce⟩ := exists_hasDerivAt_eq_slope f d hx
    (fun y _ => (hf y).continuousAt.continuousWithinAt) (fun y _ => hf y)
 have t := h c hc.1
 rw [ce,sub_zero] at t
 have tt := (lt_div_iff₀ hx).mp t
 linarith
theorem tp (n : ℕ) (x : ℝ) (hx : 0<x) : 0<T n x := by
 induction n generalizing x with
 | zero => simpa [T,E] using Real.exp_pos x
 | succ n ih =>
   have p := inc (dt n) ih hx
   rwa [tz] at p
theorem tailLo (n : ℕ) (x : ℝ) (hx : 0<x) :
 0 < x*P n x-((n:ℝ)+1-x)*T (n+1) x := by
 have aux : ∀ m : ℕ, ∀ y : ℝ, 0<y → 0<y*T m y-(m:ℝ)*T (m+1) y := by
   intro m
   induction m with
   | zero =>
     intro y hy
     simpa using mul_pos hy (tp 0 y hy)
   | succ m ih =>
     intro y hy
     let f := fun a : ℝ => a*T (m+1) a-((m:ℝ)+1)*T (m+2) a
     have der : ∀ a, HasDerivAt f (a*T m a-(m:ℝ)*T (m+1) a) a := by
       intro a
       convert ((hasDerivAt_id' a).mul (dt m a)).sub ((dt (m+1) a).const_mul ((m:ℝ)+1)) using 1
       ring
     have v := inc der ih hy
     simpa [f,tz] using v
 have w := aux (n+1) x hx
 push_cast at w
 have b := recur n x
 unfold T at *
 rw [en (n+1)] at w
 nlinarith
theorem headLo (n : ℕ) (x : ℝ) (hx : 0<x) :
 (x-n+1)*E n x≤(n:ℝ)*P n x := by
 induction n with
 | zero => simp [E]
 | succ n ih =>
   push_cast
   rw [recur,en]
   have a : 0 ≤ E n x := by
     clear ih
     induction n with
     | zero => simp [E]
     | succ n h => rw [E];unfold P; positivity
   nlinarith
theorem ep (n : ℕ) (x : ℝ) (hx : 0<x) (hn : 0<n) : 0<E n x := by
 induction n with
 | zero => omega
 | succ n ih =>
   by_cases q : n=0
   · subst n; norm_num [E,P]
   have b := ih (by omega)
   rw [E]
   unfold P
   positivity
def F (n : ℕ) (x : ℝ) := x*E n x+n*T (n+1) x
def U (n : ℕ) (x : ℝ) := n*T (n+1) x/F n x
def R (n : ℕ) (x : ℝ) := x*P n x/T (n+1) x
def L (n : ℕ) (x : ℝ) := R n x-1+U n x
theorem bounds (n : ℕ) (x : ℝ) (hx : 0<x) (hn : 0<n) :
 0<U n x ∧ U n x<1 ∧ (n:ℝ)+1-x<R n x ∧ R n x<(n:ℝ)+1 ∧ 0<L n x := by
 have e := ep n x hx hn
 have t := tp (n+1) x hx
 have p : 0 < (n:ℝ) := by positivity
 have f : 0<F n x := by unfold F; positivity
 have r : (n:ℝ)+1-x<R n x := (lt_div_iff₀ t).mpr (sub_pos.mp (tailLo n x hx))
 have s : R n x<(n:ℝ)+1 := by
   apply (div_lt_iff₀ t).mpr
   rw [← recur n x]
   apply mul_lt_mul_of_pos_left _ (by positivity)
   have a := tp (n+2) x hx
   unfold T at *
   rw [en (n+1)] at a
   linarith
 have u : 0<U n x := by unfold U; positivity
 have z : U n x<1 := by
   apply (div_lt_iff₀ f).mpr
   unfold F
   nlinarith
 refine ⟨u,z,r,s,?_⟩
 have rp : 0<R n x := by unfold R P; positivity
 have eq : R n x*T (n+1) x=x*P n x := div_mul_cancel₀ _ t.ne'
 have aux : 0 < (R n x-1)*E n x+n*P n x := by
   nlinarith [headLo n x hx,mul_lt_mul_of_pos_right r e]
 unfold L U
 have w : (1-R n x)*F n x < n*T (n+1) x := by
   unfold F
   nlinarith only [mul_pos hx aux,congrArg (fun y => (n:ℝ)*y) eq]
 linarith [(lt_div_iff₀ f).mpr w]
theorem df (n : ℕ) (x : ℝ) (hn : 0<n) : HasDerivAt (F n) (E n x+F n x) x := by
 cases n with
 | zero => omega
 | succ n =>
   convert ((hasDerivAt_id' x).mul (de n x)).add ((dt (n+1) x).const_mul ((↑(n+1 : ℕ)):ℝ)) using 1
   unfold F T
   rw [en (n+1),en n]
   push_cast
   linarith [recur n x]
theorem du (n : ℕ) (x : ℝ) (hx : 0<x) (hn : 0<n) :
 HasDerivAt (U n) (U n x*L n x/x) x := by
 have e := ep n x hx hn
 have t := tp (n+1) x hx
 have f : 0<F n x := by unfold F; positivity
 convert (((dt n x).const_mul (n:ℝ)).div (df n x hn) f.ne') using 1
 have g : T n x=T (n+1) x+P n x := by unfold T;rw [en];ring
 unfold L R U
 rw [g]
 field_simp
 unfold F
 ring
theorem limitZero (n : ℕ) (hn : 0<n) (x : ℝ) (hx : 0<x) :
 U n x≤x/((n:ℝ)+1) ∧ |L n x-n|≤x := by
 obtain ⟨u,_,r,s,_⟩ := bounds n x hx hn
 have e := ep n x hx hn
 have t := tp (n+1) x hx
 have f : 0<F n x := by unfold F; positivity
 have a := headLo n x hx
 have b : (n:ℝ)*P n x≤x*E n x := by
   cases n with
   | zero => omega
   | succ n =>
     push_cast
     rw [recur,en]
     have : 0≤E n x := by
       by_cases q : n=0
       · subst n; simp [E]
       exact (ep n x hx (by omega)).le
     nlinarith
 have c := sub_pos.mp (tailLo n x hx)
 have v : U n x≤x/((n:ℝ)+1) := by
   apply (div_le_div_iff₀ f (by positivity : 0<(n:ℝ)+1)).mpr
   unfold F
   nlinarith only [mul_le_mul_of_nonneg_left b hx.le,mul_le_mul_of_nonneg_left c.le (Nat.cast_nonneg (α:=ℝ) n)]
 refine ⟨v,abs_le.mpr ?_⟩
 have w : U n x≤x := v.trans (div_le_self hx.le (by simp))
 unfold L
 constructor <;> linarith
theorem limitLarge (n : ℕ) (hn : 0<n) (x : ℝ) (hx : 0<x) (h : (n:ℝ)<x) :
 0<1-U n x ∧ 1-U n x ≤ ((n:ℝ)+1)/(x-n+1) := by
 have e := ep n x hx hn
 have t := tp (n+1) x hx
 have f : 0<F n x := by unfold F; positivity
 have a := headLo n x hx
 obtain ⟨_,b,_,s,_⟩ := bounds n x hx hn
 have c := (div_lt_iff₀ t).mp s
 refine ⟨by linarith,?_⟩
 rw [show 1-U n x=x*E n x/F n x by unfold U;field_simp; unfold F;ring]
 apply (div_le_div_iff₀ f (by linarith : 0<x-n+1)).mpr
 unfold F
 have d : 0<(n:ℝ) := by positivity
 nlinarith only [mul_le_mul_of_nonneg_left a hx.le,mul_lt_mul_of_pos_left c d,
   show 0<((n:ℝ)+1)*(x*E n x) by positivity]
def Allowed (n : ℕ) (t : ℝ) : Prop :=
 ∀ x : ℝ, 0<x → -1≤t*U n x ∧ t*U n x≤1 ∧
 0≤t*U n x*(1+t*U n x-t*L n x) ∧ t*U n x*(1+t*U n x-t*L n x)≤1+t*U n x
theorem classification (n : ℕ) (hn : 0<n) (t : ℝ) :
 Allowed n t ↔ 0≤t ∧ t*n≤1 := by
 constructor
 · intro a
   have ht : 0≤t := by
     by_contra! g
     obtain ⟨h,_,b,_⟩ := a 1 one_pos
     obtain ⟨u,_,_,_,l⟩ := bounds n 1 one_pos hn
     exact (not_lt_of_ge b) (mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos g u)
       (by linarith [mul_neg_of_neg_of_pos g l]))
   refine ⟨ht,?_⟩
   by_contra! bad
   have pt : 0<t := by
     by_contra! h
     nlinarith [show (0:ℝ) < n by positivity]
   let x := (t*n-1)/(4*t)
   have hx : 0<x := div_pos (by linarith) (by positivity)
   have eq : 4*t*x=t*n-1 := by unfold x;field_simp
   have h := (a x hx).2.2.1
   obtain ⟨u,_,r,_,_⟩ := bounds n x hx hn
   have lhs : 1+t*U n x-t*L n x<0 := by
     unfold L
     nlinarith [mul_lt_mul_of_pos_left r pt]
   exact (not_lt_of_ge h) (mul_neg_of_pos_of_neg (mul_pos pt u) lhs)
 · rintro ⟨ht,k⟩ x hx
   obtain ⟨u,v,_,r,l⟩ := bounds n x hx hn
   have j : t≤1 := by
     have q : (1:ℝ)≤n := by exact_mod_cast hn
     nlinarith
   have z := mul_nonneg ht u.le
   have b : t*U n x ≤ 1 := by nlinarith
   have w : 0≤1+t*U n x-t*L n x := by
     unfold L
     nlinarith [mul_le_mul_of_nonneg_left r.le ht]
   exact ⟨by linarith,b,mul_nonneg z w,
      (mul_le_of_le_one_left w b).trans (by linarith [mul_nonneg ht l.le])⟩
theorem sharp (n : ℕ) (x : ℝ) (hx : 0<x) (hn : 0<n) : L n x < n := by
 have e := ep n x hx hn
 have t := tp (n+1) x hx
 have tt := tp (n+2) x hx
 have f : 0<F n x := by unfold F; positivity
 have d : (1:ℝ)≤n := by exact_mod_cast hn
 have b : (n:ℝ)*P n x≤x*E n x := by
   cases n with
   | zero => omega
   | succ n =>
     push_cast
     rw [recur,en]
     have : 0≤E n x := by
       by_cases q : n=0
       · subst n; simp [E]
       exact (ep n x hx (by omega)).le
     nlinarith
 have rp : 0<R n x := by unfold R P; positivity
 have eq : R n x*T (n+1) x=x*P n x := div_mul_cancel₀ _ t.ne'
 have z : U n x*(x+R n x)≤x := by
   unfold U
   rw [div_mul_eq_mul_div,div_le_iff₀ f]
   unfold F
   nlinarith only [mul_le_mul_of_nonneg_left b hx.le,congrArg (fun y => (n:ℝ)*y) eq]
 obtain ⟨_,_,r,s,_⟩ := bounds (n+1) x hx (by omega)
 push_cast at r s
 have j : ((n:ℝ)+1-R n x)*(x+R (n+1) x)=((n:ℝ)+1)*x := by
   have a : T (n+1) x=T (n+2) x+P (n+1) x := by unfold T;rw [en (n+1)];ring
   have h : ((n:ℝ)+1-R n x)*T (n+1) x=((n:ℝ)+1)*T (n+2) x := by
     linarith only [eq,recur n x,congrArg (fun y => ((n:ℝ)+1)*y) a]
   have i : R (n+1) x*T (n+2) x=x*P (n+1) x := div_mul_cancel₀ _ tt.ne'
   apply mul_right_cancel₀ t.ne'
   rw [mul_right_comm,h]
   linear_combination ((n:ℝ)+1)*i-((n:ℝ)+1)*x*a
 have k : x+R (n+1) x < ((n:ℝ)+1)*(x+R n x) := by
   by_cases v : x≥(n:ℝ)+2
   · nlinarith
   have w := (bounds n x hx hn).2.2.2.1
   have c : ((n:ℝ)+1-R n x)*((n:ℝ)+2)<((n:ℝ)+1)*x := by
     nlinarith only [j,mul_pos (sub_pos.mpr w) (show 0<x+R (n+1) x-(n+2) by linarith)]
   have g : (n:ℝ)+2<((n:ℝ)+1)^2-x/(n+2) := by
     have h : x/(n+2:ℝ)<1 := (div_lt_iff₀ (by positivity : 0<(n:ℝ)+2)).mpr (by linarith)
     nlinarith
   have m := (div_lt_iff₀ (by positivity : 0<(n:ℝ)+2)).mp (show x/(n+2:ℝ)<((n:ℝ)+1)^2-(n+2) by linarith)
   have l := mul_lt_mul_of_pos_left c (show 0<(n:ℝ)+1 by positivity)
   have o : ((n:ℝ)+2+x) < ((n:ℝ)+1)*(x+R n x) := by
     apply lt_of_mul_lt_mul_right _ (show 0≤(n:ℝ)+2 by positivity)
     linarith only [l,m]
   linarith
 have u := (bounds n x hx hn).1
 have v : 0<x+R (n+1) x := by linarith
 have y : U n x < (n:ℝ)+1-R n x := by
   apply lt_of_mul_lt_mul_right _ v.le
   rw [j]
   nlinarith only [mul_lt_mul_of_pos_left k u,mul_le_mul_of_nonneg_left z (show 0≤(n:ℝ)+1 by positivity)]
 unfold L
 linarith
theorem meanDeriv (n : ℕ) (x : ℝ) (hn : 0<n) :
 HasDerivAt (fun y => F n y/exp y) (E n x/exp x) x := by
 convert (df n x hn).div (Real.hasDerivAt_exp x) (Real.exp_pos x).ne' using 1
 field_simp
 ring
theorem retentionSlope (n : ℕ) (x : ℝ) (hx : 0<x) (hn : 0<n) :
 x * (E n x/exp x)/(F n x/exp x) = 1-U n x := by
 have e := ep n x hx hn
 have t := tp (n+1) x hx
 have f : 0<F n x := by unfold F; positivity
 unfold U
 field_simp
 unfold F
 ring
end W366
#print axioms W366.residual
#print axioms W366.residualMin
#print axioms W366.project
#print axioms W366.addLinear
#print axioms W366.reflect
#print axioms W366.sameUniform
#print axioms W366.palindrome
#print axioms W366.step
#print axioms W366.station
#print axioms W366.FDT
#print axioms W366.conditional
#print axioms W366.lazy
#print axioms W366.conservation
#print axioms W366.tilted
#print axioms W366.linearZero
#print axioms W366.mode
#print axioms W366.switch
#print axioms W366.safe
#print axioms W366.relax
#print axioms W366.spectral
#print axioms W366.angle
#print axioms W366.longMode
#print axioms W366.staticInstability
#print axioms W366.schur
#print axioms W366.passive
#print axioms W366.inertia
#print axioms W366.secondRoot
#print axioms W366.support
#print axioms W366.overlap
#print axioms W366.success
#print axioms W366.duration
#print axioms W366.clockScale
#print axioms W366.phase
#print axioms W366.port
#print axioms W366.gain
#print axioms W366.pressure
#print axioms W366.work
#print axioms W366.signed
#print axioms W366.stableZero
#print axioms W366.ppn
#print axioms W366.bd
#print axioms W366.en
#print axioms W366.recur
#print axioms W366.dp
#print axioms W366.de
#print axioms W366.dt
#print axioms W366.tz
#print axioms W366.inc
#print axioms W366.tp
#print axioms W366.tailLo
#print axioms W366.headLo
#print axioms W366.ep
#print axioms W366.bounds
#print axioms W366.df
#print axioms W366.du
#print axioms W366.limitZero
#print axioms W366.limitLarge
#print axioms W366.classification
#print axioms W366.sharp
#print axioms W366.meanDeriv
#print axioms W366.retentionSlope
