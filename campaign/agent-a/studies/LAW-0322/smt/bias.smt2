; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun k () Real)
(assert
 (>= b 0.0))
(assert
 (>= k 0.0))
(assert
 (<= k 1.0))
(assert
 (or (< (* b k) 0.0) (> (* b k) b)))
(check-sat)
