import Std
namespace Ward
set_option maxHeartbeats 2000000
def link (p : Nat → Int) (i j : Nat) := p j - p i
def travel (p : Nat → Int) (i : Nat) : List Nat → Int
| [] => 0
| j::l => link p i j + travel p j l
def dest (i : Nat) : List Nat → Nat
| [] => i
| j::l => dest j l

theorem transport (p : Nat → Int) (i : Nat) (l : List Nat) :
    travel p i l = p (dest i l) - p i := by
  induction l generalizing i with
  | nil => simp [travel,dest]
  | cons j l ih => rw [travel, ih, dest, link]; omega
theorem zeroFlux (p : Nat → Int) (i : Nat) (l : List Nat) :
    travel p i (l ++ [i]) = 0 := by
  rw [transport]
  have endp : ∀ a, dest a (l ++ [i]) = i := by
    induction l with
    | nil => simp [dest]
    | cons j l ih => intro a; exact ih j
  rw [endp]; omega

theorem covariant {M : Type} [Mul M] (I U V A B : M)
    (assoc : ∀ x y z : M, x*y*z=x*(y*z)) (id : ∀ x, I*x=x) (u : V*U=I) :
    U*A*V*(U*B*V)=U*(A*B)*V := by
  simp only [assoc]
  rw [← assoc V U, u, id]

structure Edge where
  src : Nat
  dst : Nat
  forward : src < dst
deriving DecidableEq
def divTerm (v : Nat) (e : Edge) (x : Int) :=
 (if e.dst=v then x else 0) - (if e.src=v then x else 0)
theorem causalWard (L : List Edge) (H : Edge → Edge → Int)
    (sym : ∀ e ∈ L, ∀ f ∈ L, H e f=H f e)
    (ret : ∀ e ∈ L, ∀ f ∈ L, e.dst < f.dst → H e f=0)
    (ward : ∀ e ∈ L, ∀ v, (L.map (fun f => divTerm v f (H e f))).sum=0)
    (e : Edge) (he : e ∈ L) (f : Edge) (hf : f ∈ L) : H e f=0 := by
  have support : ∀ a ∈ L, a.dst ≠ e.dst → H e a=0 := by
    intro a ha h
    by_cases hlt : e.dst < a.dst
    · exact ret e he a ha hlt
    rw [sym e he a ha,ret a ha e he (by omega)]
  by_cases h : f.dst = e.dst
  case neg => exact support f hf h
  have co : ∀ a ∈ L, divTerm f.src a (H e a) = if a = f then -H e f else 0 := by
    intro a ha
    have h1 : f.src ≠ e.dst := by have := f.forward; omega
    by_cases hs : a.dst = e.dst
    · by_cases hs' : a.src = f.src
      · have : a = f := by cases a; cases f; simp_all
        subst a
        simp [divTerm, show f.dst ≠ f.src by omega]
      · have hne : a ≠ f := by intro r; exact hs' (congrArg Edge.src r)
        simp [divTerm, hs,hs',hne,Ne.symm h1]
    · have hne : a ≠ f := by intro r; subst a; contradiction
      simp [divTerm, support a ha hs,hne]
  have eq := ward e he f.src
  rw [List.map_congr_left co] at eq
  have total : ∀ l : List Edge, (l.map (fun a => if a=f then -H e f else 0)).sum =
       (l.count f : Int)*(-H e f) := by
    intro l
    induction l with
    | nil => simp
    | cons a l ih =>
      by_cases ha : a=f
      · subst a; simp [ih,List.count_cons,Int.add_mul,Int.add_comm]
      · simp [ih,List.count_cons,ha]
  rw [total] at eq
  have pos := List.count_pos_iff.mpr hf
  have := Int.mul_eq_zero.mp eq
  omega
end Ward

namespace Ward
-- Same result for an arbitrary scalar type, in particular a real kernel.
-- The incidence form is incoming sum = outgoing sum. A simple graph
-- has no repeated edge. No multiplication by the number of occurrences.
def tot {T M : Type} [Zero M] [Add M] (g : T → M) : List T → M
| [] => 0
| a::l => g a + tot g l
theorem oneEntry {T M : Type} [Zero M] [Add M] [DecidableEq T]
    (zl : ∀ x : M, 0+x=x) (zr : ∀ x : M, x+0=x)
    (g : T → M) (f : T) (L : List T) (uniq : L.Nodup)
    (cond : ∀ a ∈ L, a ≠ f → g a=0) :
    tot g L = if f ∈ L then g f else 0 := by
  induction L with
  | nil => simp [tot]
  | cons a l ih =>
    have hn := List.nodup_cons.mp uniq
    rw [tot, ih hn.2 (fun x hx => cond x (List.mem_cons_of_mem _ hx))]
    by_cases h : a=f
    · subst a; simp [hn.1,zr]
    · rw [cond a (by simp) h,zl]
      simp [Ne.symm h]

theorem response {M : Type} [Zero M] [Add M]
    (zl : ∀ x : M, 0+x=x) (zr : ∀ x : M, x+0=x)
    (L : List Edge) (uniq : L.Nodup) (H : Edge → Edge → M)
    (sym : ∀ e ∈ L, ∀ f ∈ L, H e f=H f e)
    (ret : ∀ e ∈ L, ∀ f ∈ L, e.dst < f.dst → H e f=0)
    (ward : ∀ e ∈ L, ∀ v, tot (fun a => if a.dst=v then H e a else 0) L =
                            tot (fun a => if a.src=v then H e a else 0) L)
    (e : Edge) (he : e ∈ L) (f : Edge) (hf : f ∈ L) : H e f=0 := by
  have sup : ∀ a ∈ L, a.dst ≠ e.dst → H e a=0 := by
    intro a ha h
    by_cases hlt : e.dst < a.dst
    · exact ret e he a ha hlt
    rw [sym e he a ha,ret a ha e he (by omega)]
  by_cases h : f.dst = e.dst
  case neg => exact sup f hf h
  have ht := f.forward
  have eq := ward e he f.src
  rw [oneEntry zl zr _ f L uniq,oneEntry zl zr _ f L uniq] at eq
  · simpa [hf, show f.dst ≠ f.src by omega] using eq.symm
  · intro a ha ne
    by_cases a1 : a.src = f.src
    · have a2 : a.dst ≠ e.dst := by
        intro same
        apply ne
        cases a; cases f; simp_all
      simp [sup a ha a2]
    · simp [a1]
  · intro a ha _
    by_cases a1 : a.dst = f.src
    · simp [sup a ha (by omega)]
    · simp [a1]

-- The energy flux out of a region is its commutator with the complement.
-- No assumption of commuting local terms.
theorem stress {M : Type} [Add M] [Sub M] [Mul M]
    (dist : ∀ a b c : M, (a+b)*c=a*c+b*c)
    (rdist : ∀ a b c : M, a*(b+c)=a*b+a*c)
    (cancel : ∀ a b c : M, (a+b)-(a+c)=b-c)
    (inside outside : M) :
    (inside+outside)*inside-inside*(inside+outside) =
    outside*inside-inside*outside := by rw [dist,rdist,cancel]

theorem incidence (q u v j : Int) (hq : q=v-u) :
    q*j=v*j-u*j := by rw [hq, Int.sub_mul]
theorem wardVertex (E1 E2 p q j w : Int)
    (spatial : q*j=E2-E1) :
    w-q*j=(p+w-E2)-(p-E1) := by omega
theorem lapse (a b u : Int) (eig : a*u=b*u) (neq : a ≠ b) :
    u=0 := by
  have z : (a-b)*u=0 := by rw [Int.sub_mul,eig];omega
  have := Int.mul_eq_zero.mp z
  omega
theorem improve (x y z : Int) : (x+z)+(y-z)=x+y := by omega
#print axioms response
#print axioms zeroFlux
#print axioms covariant
#print axioms stress
#print axioms wardVertex
#print axioms lapse
end Ward

namespace Ward
-- Finite functional calculus. R is the unique positive square root.
-- C is unitary conjugation. tr may also be any similarity invariant.
theorem gaugeRoot {M T : Type} [Mul M] [Add M]
    (C R : M → M) (pos : M → Prop) (tr : M → T)
    (mul : ∀ a b, C (a*b) = C a * C b)
    (add : ∀ a b, C (a+b) = C a + C b)
    (keeps : ∀ a, pos a → pos (C a))
    (inv : ∀ a, tr (C a)=tr a)
    (K J : M)
    (ps : pos (R (K*K))) (sq : R (K*K)*R (K*K)=K*K)
    (unique : ∀ a, pos a → a*a=C K*C K → a=R (C K*C K)) :
    C (R (K*K))=R (C K*C K) ∧
    tr (R (C K*C K)+C J)=tr (R (K*K)+J) := by
  have eq := unique (C (R (K*K))) (keeps _ ps) (by rw [← mul,sq,mul])
  exact ⟨eq, by rw [← eq, ← add,inv]⟩

-- Every differentiable congruence on the given variables has zero
-- null compression at first order, even for an indefinite form.
theorem tangent {M : Type} [Mul M] [Add M] [Zero M]
    (assoc : ∀ a b c : M, (a*b)*c=a*(b*c))
    (dist : ∀ a b c : M, a*(b+c)=a*b+a*c)
    (rdist : ∀ a b c : M, (a+b)*c=a*c+b*c)
    (lzero : ∀ a : M, 0*a=0) (rzero : ∀ a : M, a*0=0)
    (zz : (0:M)+0=0)
    (q r A B K : M) (left : q*K=0) (right : K*r=0) :
    q*((A*K+K*B)*r)=0 := by
  have extra : ∀ a b : M, (a+b)*r=a*r+b*r := fun a b => rdist a b r
  rw [extra,assoc A K r,right,rzero,dist,rzero,assoc K B r,← assoc q K,left,lzero,zz]
#print axioms gaugeRoot
#print axioms tangent
end Ward

namespace Ward
-- Necessity of a vanishing compressed divergence. If the two relevant
-- columns are independent, an outer-product equality is impossible.
theorem columnTest {M : Type} [Zero M] [Mul M]
    (a b : Nat → M) (k : Nat) (nonzero : a k ≠ 0)
    (indep : ∀ x y : M, (∀ i, a i*x=b i*y) → y=0)
    (ward : ∀ i, a i*b k=b i*a k) : False :=
  nonzero (indep (b k) (a k) ward)
theorem onlyContact {M : Type} [Zero M] [Mul M]
    (x y : Nat → M) (c : M)
    (fullRank : ∀ a b : M, (∀ i, x i*a=y i*b) → c*b=0)
    (t : M) (inj : ∀ a : M, a*t=0 → a=0)
    (s : M) (equal : ∀ i, x i*s=y i*t) : c=0 :=
  inj c (fullRank s t equal)
#print axioms onlyContact
end Ward
