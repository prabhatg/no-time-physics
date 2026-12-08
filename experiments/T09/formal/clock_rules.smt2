; Exact algebraic supplement for T07 / T09. Each check is independent.
; Inputs are arbitrary reals unless further constrained.
(set-logic ALL)
(declare-const r Real)   ; r = g_B / g_A, real; g_A nonzero
(declare-const x Real) (declare-const y Real) ; complex amplitude at A = x+i y
(declare-const u Real) (declare-const v Real) ; source amplitude = u+i v
(declare-const k Real) (declare-const l Real) ; common multiplier = k+i l
(declare-const c Real) (declare-const delta Real) ; local A contact; excess B contact
(define-fun mr ((ar Real) (ai Real) (br Real) (bi Real)) Real (- (* ar br) (* ai bi)))
(define-fun mi ((ar Real) (ai Real) (br Real) (bi Real)) Real (+ (* ar bi) (* ai br)))
(define-fun norm2 ((ar Real) (ai Real)) Real (+ (* ar ar) (* ai ai)))

(echo "probe_blind_linear_term")
(push)
; A neighbor hopping or local loss term multiplies both complex amplitudes equally.
(assert (or (distinct (mr k l (* r x) (* r y)) (* r (mr k l x y)))
            (distinct (mi k l (* r x) (* r y)) (* r (mi k l x y)))))
(check-sat)
(pop)

(echo "contact_dark_drive")
(push)
; d_t a = -i c S, d_t b = -i (r*c + delta) S, apart from blind terms.
(define-fun driveRe () Real (- (* (+ (* r c) delta) v) (* r c v)))
(define-fun driveIm () Real (- (* (- (+ (* r c) delta)) u) (* r (- c) u)))
(assert (or (distinct driveRe (* delta v)) (distinct driveIm (* (- delta) u))))
(check-sat)
(pop)

(echo "bright_readouts")
(push)
; rho[j,S] = amplitude_j * conj(amplitude_S), before common flux weighting.
(assert (or
  (distinct (* 2 (mr (* r x) (* r y) u (- v))) (* r 2 (mr x y u (- v))))
  (distinct (* (- 2) (mi (* r x) (* r y) u (- v))) (* r (- 2) (mi x y u (- v))))
  (distinct (norm2 (* r x) (* r y)) (* r r (norm2 x y)))))
(check-sat)
(pop)

(echo "common_weighted_sum")
(push)
; Scalar relation b = r*a passes through weighted addition; use r^2 for populations.
(assert (distinct (+ (* k r x) (* l r y)) (* r (+ (* k x) (* l y)))))
(check-sat)
(pop)

(echo "common_normalization")
(push)
; m is the collected mass. Linear relation survives a common positive denominator.
(declare-const m Real) (declare-const an Real) (declare-const bn Real)
(assert (> m 0))
(assert (= (* m an) x))
(assert (= (* m bn) (* r x)))
(assert (distinct bn (* r an)))
(check-sat)
(pop)

(echo "broken_contact_drives_dark_component")
(push)
; Any nonzero excess contact with nonzero local complex S produces a dark source.
(assert (distinct delta 0))
(assert (or (distinct u 0) (distinct v 0)))
(assert (= (* delta v) 0))
(assert (= (* (- delta) u) 0))
(check-sat)
(pop)

(echo "equal_A_unequal_B_excludes_transfer")
(push)
; Are two equal A readings and different B outcomes compatible with one B=F(A)?
(declare-const a1 Real) (declare-const a2 Real)
(declare-const b1 Real) (declare-const b2 Real)
(declare-fun transfer (Real) Real)
(assert (= a1 a2)) (assert (distinct b1 b2))
(assert (= b1 (transfer a1))) (assert (= b2 (transfer a2)))
(check-sat)
(pop)

(echo "noninjective_A_control")
(push)
; An underlying scalar interval may differ while A agrees. A-only sufficiency fails.
(declare-const t1 Real) (declare-const t2 Real)
(declare-fun readA (Real) Real) (declare-fun readB (Real) Real)
(assert (= t1 1)) (assert (= t2 2))
(assert (= (readA t1) (readA t2))) (assert (distinct (readB t1) (readB t2)))
(check-sat)
(pop)
