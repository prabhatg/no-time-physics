; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun k () Real)
(assert
 (>= t 0.0))
(assert
 (> k 0.0))
(assert
 (< (- k (/ t 4.0)) 0.0))
(assert
 (<= t (* 4.0 k)))
(check-sat)
