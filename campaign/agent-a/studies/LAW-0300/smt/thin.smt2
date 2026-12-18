; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (<= x 1.0))
(assert
 (and (distinct (+ (* x (- 1.0 x)) (* x x)) x) true))
(check-sat)
