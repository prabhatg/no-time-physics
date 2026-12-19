; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun t () Real)
(assert
 (>= r (- 1.0)))
(assert
 (<= r 1.0))
(assert
 (>= t 0.0))
(assert
 (<= t 1.0))
(assert
 (or (< (+ 1.0 (* r t)) 0.0) (> (+ 1.0 (* r t)) 2.0)))
(check-sat)
