import Mathlib
/-!
LAW-0489. Counters, carriers and counts only.

`s` is the count ratio of one exchange: B's count between receptions over A's count between
emissions. `r` is the square root of the ratio of the two directions when they differ.
Speeds are radar speeds in carrier units. Nothing here assumes a metric or a boost.
-/

namespace L489

/-- Clear denominators and close by ring arithmetic, whichever step finishes the goal. -/
macro "fr" : tactic => `(tactic| first | (field_simp; ring1) | (field_simp; done) | ring1)

section ordered
variable {F : Type} [Field F] [LinearOrder F] [IsStrictOrderedRing F]

/-- A sends at count T. B receives at s T and answers. A receives at s (s T).
Radar speed and B's rate follow from the two counts. -/
theorem radarRate (s T : F) (hs : 0 < s) :
    (s * (s * T) - T) / 2 = (s ^ 2 - 1) / (s ^ 2 + 1) * ((T + s * (s * T)) / 2) ∧
    s * T = 2 * s / (s ^ 2 + 1) * ((T + s * (s * T)) / 2) := by
  have h2 : s ^ 2 + 1 ≠ 0 := by positivity
  constructor <;> fr

/-- The rate factor and the radar speed obey the hyperbolic relation. -/
theorem gammaBeta (s : F) (hs : 0 < s) :
    ((s ^ 2 + 1) / (2 * s)) ^ 2 * (1 - ((s ^ 2 - 1) / (s ^ 2 + 1)) ^ 2) = 1 := by
  have h1 : s ≠ 0 := ne_of_gt hs
  have h2 : s ^ 2 + 1 ≠ 0 := by positivity
  fr

/-- Radar coordinates of one event from the counts of two probes. Right-moving carriers
carry count a to s a, left-moving carriers carry count b to s b. -/
theorem lorentzFromCounts (s a1 a2 : F) (hs : 0 < s) :
    (s * a1 + a2 / s) / 2
      = (s + 1 / s) / 2 * ((a1 + a2) / 2) - (s - 1 / s) / 2 * ((a2 - a1) / 2) ∧
    (a2 / s - s * a1) / 2
      = (s + 1 / s) / 2 * ((a2 - a1) / 2) - (s - 1 / s) / 2 * ((a1 + a2) / 2) := by
  have h : s ≠ 0 := ne_of_gt hs
  constructor <;> fr

/-- Without exchange symmetry the two directions have ratios r s and s / r,
and the same map is multiplied by r. -/
theorem scaledFromCounts (s r a1 a2 : F) (hs : 0 < s) (hr : 0 < r) :
    (r * s * a1 + a2 / (s / r)) / 2
      = r * ((s + 1 / s) / 2 * ((a1 + a2) / 2) - (s - 1 / s) / 2 * ((a2 - a1) / 2)) ∧
    (a2 / (s / r) - r * s * a1) / 2
      = r * ((s + 1 / s) / 2 * ((a2 - a1) / 2) - (s - 1 / s) / 2 * ((a1 + a2) / 2)) := by
  have h : s ≠ 0 := ne_of_gt hs
  have h' : r ≠ 0 := ne_of_gt hr
  constructor <;> fr

/-- The moving counter then runs at r over the rate factor. -/
theorem scaledRate (s r T : F) (hs : 0 < s) (hr : 0 < r) :
    r * s * T = r * (2 * s / (s ^ 2 + 1)) * ((T + s / r * (r * s * T)) / 2) := by
  have h : s ≠ 0 := ne_of_gt hs
  have h' : r ≠ 0 := ne_of_gt hr
  have h2 : s ^ 2 + 1 ≠ 0 := by positivity
  fr

/-- A positive number that is its own inverse is one. -/
theorem selfInverse (r : F) (hr : 0 < r) (h : r * r = 1) : r = 1 := by
  have e : (r - 1) * (r + 1) = 0 := by linear_combination h
  rcases mul_eq_zero.mp e with h1 | h1
  · linarith
  · linarith

/-- If the scale of each pair is inverse to the scale of the reversed pair and is
unchanged by exchanging the two probes, every scale is one. -/
theorem symmetricScale {P : Type} (rho : P → P → F)
    (hinv : ∀ a b, rho a b * rho b a = 1) (hpos : ∀ a b, 0 < rho a b)
    (hsym : ∀ a b, rho a b = rho b a) : ∀ a b, rho a b = 1 := by
  intro a b
  have h := hinv a b
  rw [← hsym a b] at h
  exact selfInverse _ (hpos a b) h

/-- A counter carried out with ratio s and back with ratio 1 / s. tau is its count at the
turn. The home count exceeds the carried count by 2 a (s - 1) / (s + 1), a the radar distance. -/
theorem lostTicks (s tau : F) (hs : 0 < s) :
    (s * tau + tau / s) - 2 * tau = 2 * ((s * tau - tau / s) / 2) * (s - 1) / (s + 1) := by
  have h : s ≠ 0 := ne_of_gt hs
  have h2 : s + 1 ≠ 0 := by positivity
  fr

/-- The same loss in terms of the rate factor and radar speed. -/
theorem lostTicksGamma (s : F) (hs : 0 < s) :
    (s - 1) / (s + 1) = ((s - 1 / s) / 2) / ((s + 1 / s) / 2 + 1) := by
  have h : s ≠ 0 := ne_of_gt hs
  have h2 : s + 1 ≠ 0 := by positivity
  have h3 : (s + 1 / s) / 2 + 1 ≠ 0 := by positivity
  rw [eq_div_iff h3]
  fr

/-- Relay multiplies count ratios, which is the composition of radar speeds. -/
theorem composition (s1 s2 : F) (h1 : 0 < s1) (h2 : 0 < s2) :
    ((s1 * s2) ^ 2 - 1) / ((s1 * s2) ^ 2 + 1)
      = ((s1 ^ 2 - 1) / (s1 ^ 2 + 1) + (s2 ^ 2 - 1) / (s2 ^ 2 + 1))
        / (1 + (s1 ^ 2 - 1) / (s1 ^ 2 + 1) * ((s2 ^ 2 - 1) / (s2 ^ 2 + 1))) := by
  have a1 : s1 ^ 2 + 1 ≠ 0 := by positivity
  have a2 : s2 ^ 2 + 1 ≠ 0 := by positivity
  have a3 : (s1 * s2) ^ 2 + 1 ≠ 0 := by positivity
  have key : 1 + (s1 ^ 2 - 1) / (s1 ^ 2 + 1) * ((s2 ^ 2 - 1) / (s2 ^ 2 + 1))
      = 2 * ((s1 * s2) ^ 2 + 1) / ((s1 ^ 2 + 1) * (s2 ^ 2 + 1)) := by
    fr
  have a4 : 1 + (s1 ^ 2 - 1) / (s1 ^ 2 + 1) * ((s2 ^ 2 - 1) / (s2 ^ 2 + 1)) ≠ 0 := by
    rw [key]
    positivity
  rw [eq_div_iff a4, key]
  fr

/-- The boost and shift loop. An event that B assigns time 0 and distance a is
assigned time (gamma beta) a by A. No constant appears. -/
theorem offsetLoop (g gb tA xA a : F) (hg : g ^ 2 - gb ^ 2 = 1)
    (h1 : g * tA - gb * xA = 0) (h2 : g * xA - gb * tA = a) : tA = gb * a := by
  linear_combination (-tA) * hg + g * h1 + gb * h2

/-- A clock built from the carrier and moving through a medium of the carrier has the
same count ratio toward and from a probe at rest in the medium. -/
theorem carrierClock (e : F) (he : 0 < e) :
    1 / ((e ^ 2 + 1) / (2 * e) * (1 - (e ^ 2 - 1) / (e ^ 2 + 1))) = e ∧
    (e ^ 2 + 1) / (2 * e) * (1 + (e ^ 2 - 1) / (e ^ 2 + 1)) = e := by
  have h : e ≠ 0 := ne_of_gt he
  have h2 : e ^ 2 + 1 ≠ 0 := by positivity
  constructor
  · have k : (e ^ 2 + 1) / (2 * e) * (1 - (e ^ 2 - 1) / (e ^ 2 + 1)) = 1 / e := by
      fr
    rw [k, one_div_one_div]
  · field_simp
    ring

end ordered

section plain
variable {F : Type} [Field F]

/-- Two beams tuned to one moving counter of rate n0: the product of the two
laboratory rates is n0 squared times r squared. -/
theorem twoBeam (s r n0 : F) (h : s ≠ 0) :
    (n0 * (r * s)) * (n0 / (s / r)) = n0 ^ 2 * r ^ 2 := by
  fr

/-- A counter that keeps absolute counts in the same medium has unequal ratios.
Their quotient is the square of the rate factor. -/
theorem absoluteCounter (b : F) (h1 : 1 - b ≠ 0) (h2 : 1 + b ≠ 0) :
    1 / (1 - b) / (1 + b) = 1 / (1 - b ^ 2) := by
  have h3 : 1 - b ^ 2 ≠ 0 := by
    have : 1 - b ^ 2 = (1 - b) * (1 + b) := by ring
    rw [this]
    exact mul_ne_zero h1 h2
  fr

/-- Carriers that keep the motion of their emitter, with absolute counters.
Both directions take the same time. -/
theorem emissionReciprocal (b t : F) (h1 : 1 - b ≠ 0) :
    t / (1 - b) - t = b * (t / (1 - b)) ∧
    b * t + (-1 + b) * (t / (1 - b) - t) = 0 := by
  constructor <;> fr

/-- With such carriers relay fails by a fixed amount. -/
theorem emissionDefect (b1 b2 : F) (h1 : 1 - b1 ≠ 0) (h2 : 1 - b2 ≠ 0)
    (h3 : 1 - b1 - b2 ≠ 0) :
    1 / (1 - b1) * (1 / (1 - b2)) - 1 / (1 - b1 - b2)
      = -(b1 * b2) / ((1 - b1) * (1 - b2) * (1 - b1 - b2)) := by
  fr

/-- Closure. In any Lie algebra, with the brackets written with free coefficients
p, q, e, r, the Jacobi identity of two boosts and one shift ties them together. -/
theorem jacobiTie {L : Type} [LieRing L] [LieAlgebra F L]
    (H P1 P2 J K1 K2 : L) (p q e r : F)
    (h1 : ⁅K2, P1⁆ = 0) (h2 : ⁅P1, K1⁆ = p • H) (h3 : ⁅K1, K2⁆ = q • J)
    (h4 : ⁅K2, H⁆ = e • P2) (h5 : ⁅P1, J⁆ = r • P2) :
    (p * e + q * r) • P2 = 0 := by
  have j := lie_jacobi K1 K2 P1
  rw [h1, h2, h3, lie_zero, zero_add, lie_smul, lie_smul, h4, h5, smul_smul, smul_smul,
    ← add_smul] at j
  exact j

/-- With the brackets of the decision record, boost on time shift gives the shift and
a rotation turns shift 1 into shift 2. The boost and boost coefficient is then minus the
boost and shift coefficient: one constant. -/
theorem oneConstant {L : Type} [LieRing L] [LieAlgebra F L]
    (H P1 P2 J K1 K2 : L) (mu nu : F) (hP : P2 ≠ 0)
    (h1 : ⁅K2, P1⁆ = 0) (h2 : ⁅K1, P1⁆ = nu • H) (h3 : ⁅K1, K2⁆ = mu • J)
    (h4 : ⁅K2, H⁆ = P2) (h5 : ⁅J, P1⁆ = P2) : mu = -nu := by
  have h2' : ⁅P1, K1⁆ = (-nu) • H := by rw [← lie_skew, h2, neg_smul]
  have h4' : ⁅K2, H⁆ = (1 : F) • P2 := by rw [h4, one_smul]
  have h5' : ⁅P1, J⁆ = (-1 : F) • P2 := by rw [← lie_skew, h5, neg_smul, one_smul]
  have t := jacobiTie H P1 P2 J K1 K2 (-nu) mu 1 (-1) h1 h2' h3 h4' h5'
  rcases smul_eq_zero.mp t with h | h
  · linear_combination -h
  · exact absurd h hP

/-- The turn of a gyroscope carried through two perpendicular boosts u then w.
With cosine c and sine s as given, the turned product is a pure boost. -/
theorem gyroTurn (u w gu gw c s : F) (hu : gu ^ 2 * (1 - u ^ 2) = 1)
    (hw : gw ^ 2 * (1 - w ^ 2) = 1) (hD : 1 + gu * gw ≠ 0)
    (hc : c * (1 + gu * gw) = gu + gw) (hs : s * (1 + gu * gw) = gu * gw * u * w) :
    c * u + s * gw * w = gw * u ∧
    c * gw * gu * w - s * gu * u = gw * w ∧
    s * gw = -(s * gu) + c * gw * gu * u * w := by
  refine ⟨?_, ?_, ?_⟩
  · apply mul_right_cancel₀ hD
    linear_combination u * hc + gw * w * hs - u * gu * hw
  · apply mul_right_cancel₀ hD
    linear_combination gw * gu * w * hc - gu * u * hs + gw * w * hu
  · apply mul_right_cancel₀ hD
    linear_combination (gw + gu) * hs - gw * gu * u * w * hc

/-- The cosine and sine of the turn are those of an angle. -/
theorem gyroAngle (u w gu gw c s : F) (hu : gu ^ 2 * (1 - u ^ 2) = 1)
    (hw : gw ^ 2 * (1 - w ^ 2) = 1) (hD : 1 + gu * gw ≠ 0)
    (hc : c * (1 + gu * gw) = gu + gw) (hs : s * (1 + gu * gw) = gu * gw * u * w) :
    c ^ 2 + s ^ 2 = 1 := by
  have hD2 : (1 + gu * gw) ^ 2 ≠ 0 := pow_ne_zero 2 hD
  apply mul_right_cancel₀ hD2
  linear_combination (c * (1 + gu * gw) + gu + gw) * hc
    + (s * (1 + gu * gw) + gu * gw * u * w) * hs
    - gw ^ 2 * hu - gu ^ 2 * hw + gu ^ 2 * (1 - u ^ 2) * hw + hu

/-- Spin precession read against the orbit, in units of the field rate. lam is the
gyroscope coefficient over the clock coefficient. -/
theorem gyroReadout (a lam g : F) (hg : g ≠ 0) :
    (1 + a) - lam * (g - 1) / g - 1 / g = a + (1 - lam) * (g - 1) / g := by
  fr

/-- A clock of carrier speed 1 on a rod that contracts by q. Longitudinal round trip
against the transverse one. -/
theorem twoCarrier (L q b g : F) (hg : g ^ 2 * (1 - b ^ 2) = 1) (h1 : 1 - b ≠ 0)
    (h2 : 1 + b ≠ 0) : L * q / (1 - b) + L * q / (1 + b) = 2 * L * g * (q * g) := by
  rw [div_add_div _ _ h1 h2, div_eq_iff (mul_ne_zero h1 h2)]
  linear_combination (-(2 * L * q)) * hg

/-- If the two round trips agree at a nonzero speed, the rod carrier and the clock
carrier have the same speed. -/
theorem sameCarrier (b c2 q g : F) (hb : b ≠ 0) (hc : c2 ≠ 0)
    (hq : q ^ 2 = 1 - b ^ 2 / c2 ^ 2) (hg : g ^ 2 * (1 - b ^ 2) = 1)
    (h : (q * g) ^ 2 = 1) : c2 ^ 2 = 1 := by
  have hc2 : c2 ^ 2 ≠ 0 := pow_ne_zero 2 hc
  have t : q ^ 2 * c2 ^ 2 = c2 ^ 2 - b ^ 2 := by
    rw [hq]
    fr
  have hg0 : g ^ 2 ≠ 0 := by
    intro h0
    rw [h0, zero_mul] at hg
    exact zero_ne_one hg
  have e : g ^ 2 * (b ^ 2 * (c2 ^ 2 - 1)) = 0 := by
    linear_combination (-(g ^ 2)) * t + c2 ^ 2 * h - c2 ^ 2 * hg
  rcases mul_eq_zero.mp e with h0 | h0
  · exact absurd h0 hg0
  · rcases mul_eq_zero.mp h0 with h3 | h3
    · exact absurd h3 (pow_ne_zero 2 hb)
    · linear_combination h3

/-- Two opposite carriers of total energy e are counted with energy gamma e by a
probe with count ratio s. -/
theorem carrierEnergy (s e : F) :
    e / 2 * s + e / 2 / s = (s + 1 / s) / 2 * e := by
  ring1

/-- The energy of motion falls by (gamma - 1) e when internal energy e leaves. -/
theorem inertia (g M e : F) : (g * M - M) - (g * (M - e) - (M - e)) = (g - 1) * e := by
  ring

/-- One carrier: a longer route and a delay at the reflector give the same echo. -/
theorem echoDegenerate (d tau x : F) : 2 * d + tau = 2 * (d + x) + (tau - 2 * x) := by
  ring

/-- Two carriers with speed ratio r, two reflector positions u and v, one common delay:
the ratio and the delay follow from four echo counts. -/
theorem twoCarrierDelay (u v r tau : F) (hr : r ≠ 0) (hr1 : r - 1 ≠ 0) (huv : v - u ≠ 0) :
    ((v + tau) - (u + tau)) / ((v / r + tau) - (u / r + tau)) = r ∧
    (r * (u / r + tau) - (u + tau)) / (r - 1) = tau := by
  have e : (v / r + tau) - (u / r + tau) = (v - u) / r := by ring1
  have e0 : (v - u) / r ≠ 0 := div_ne_zero huv hr
  constructor
  · rw [e, div_eq_iff e0]
    fr
  · rw [div_eq_iff hr1]
    fr

/-- Relay makes the scale of a pair a quotient of one number per probe. -/
theorem scaleIsRate {P : Type} (rho : P → P → F) (o : P)
    (hrelay : ∀ a b c, rho a c = rho a b * rho b c) (hne : ∀ a, rho o a ≠ 0) :
    ∀ a b, rho a b = rho o b / rho o a := by
  intro a b
  rw [eq_div_iff (hne a), mul_comm]
  exact (hrelay o a b).symm

end plain

end L489

#print axioms L489.radarRate
#print axioms L489.gammaBeta
#print axioms L489.lorentzFromCounts
#print axioms L489.scaledFromCounts
#print axioms L489.scaledRate
#print axioms L489.selfInverse
#print axioms L489.symmetricScale
#print axioms L489.lostTicks
#print axioms L489.lostTicksGamma
#print axioms L489.composition
#print axioms L489.offsetLoop
#print axioms L489.carrierClock
#print axioms L489.twoBeam
#print axioms L489.absoluteCounter
#print axioms L489.emissionReciprocal
#print axioms L489.emissionDefect
#print axioms L489.jacobiTie
#print axioms L489.oneConstant
#print axioms L489.gyroTurn
#print axioms L489.gyroAngle
#print axioms L489.gyroReadout
#print axioms L489.twoCarrier
#print axioms L489.sameCarrier
#print axioms L489.carrierEnergy
#print axioms L489.inertia
#print axioms L489.echoDegenerate
#print axioms L489.twoCarrierDelay
#print axioms L489.scaleIsRate
