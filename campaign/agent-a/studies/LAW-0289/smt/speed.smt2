; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun g () Real)
(assert
 (>= x 0.0))
(assert
 (<= x 1.0))
(assert
 (>= g 3.0))
(assert
 (<= (/ g 12.0) (* x (- 1.0 x))))
(assert
 (or (and (distinct (* 2.0 x) 1.0) true) (and (distinct g 3.0) true)))
(check-sat)
