; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun x () Real)
(declare-fun t () Real)
(assert
 (>= r 0.0))
(assert
 (< r 1.0))
(assert
 (> x 0.0))
(assert
 (<= (+ (* (- 1.0 r) x) (* (* r t) t)) 0.0))
(check-sat)
