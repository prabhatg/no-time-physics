; LAW-0043. Exact real arithmetic. The useful sector Gram matrices,
; useful sector masses, full support in the substitute arm and trace
; formula of the reciprocal-state reader are premises.
(set-logic QF_NRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const eta Real)
(define-fun norm2 ((u Real) (v Real)) Real (+ (* u u) (* v v)))
(define-fun norm3 ((u Real) (v Real) (w Real)) Real (+ (norm2 u v) (* w w)))
(define-fun residual5 ((u Real) (v Real) (p Real)) Real
  (+ (* (- 1 p) (norm2 u v)) (* (/ 1 2) u v)))
(define-fun residual6 ((u Real) (v Real) (w Real) (p Real)) Real
  (- (* (- 1 p) (norm3 u v w)) (* (/ 1 2) (+ (* u v) (* v w) (* w u)))))
; Can the useful-sector contribution exceed its bound while the
; difference (5 slots) or all-ones (6 slots) direction remains feasible?
(push)
(assert (and (>= (residual5 1 (- 1) eta) 0) (> (* (/ 2 5) eta) (/ 3 10))))
(check-sat)
(pop)
(push)
(assert (and (>= (residual6 1 1 1 eta) 0) (> (* (/ 3 20) eta) (/ 3 40))))
(check-sat)
(pop)
; Can either extremal residual be negative on a real vector?
(push)
(assert (< (residual5 x y (/ 3 4)) 0))
(check-sat)
(pop)
(push)
(assert (< (residual6 x y z (/ 1 2)) 0))
(check-sat)
(pop)
; A full-support damage arm is 5/8 the intact or slip state and
; 3/8 its normalized complement. x and y are their call probabilities.
(push)
(assert (and (> x 0) (<= x 1) (>= y 0) (<= y 1) (= (+ (* 5 x) (* 3 y)) 0)))
(check-sat)
(pop)
; A positive but imperfect readout compatible with that bound?
(push)
(assert (and (= x (/ 3 40)) (>= y 0) (<= y 1)
             (= (+ (* 5 x) (* 3 y)) (* 8 (/ 9 160)))))
(check-sat)
(pop)
; First column of the inverse Gram matrix. Does the corresponding
; maximally mixed trace differ from the predicted single-label mass?
(push)
(assert (and (= (+ (* 4 x) y) 4) (= (+ x (* 4 y)) 0)))
(assert (distinct (* (/ 4 16) (/ 3 4) x) (/ 1 5)))
(check-sat)
(pop)
(push)
(assert (and (= (- (* 4 x) y z) 4) (= (- (* 4 y) x z) 0) (= (- (* 4 z) x y) 0)))
(assert (distinct (* (/ 3 32) (/ 1 2) x) (/ 9 160)))
(check-sat)
(pop)
