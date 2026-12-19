; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun h () Real)
(assert
 (= k 12.0))
(assert
 (= h (/ 3.0 5.0)))
(assert
 (< (* k (- 1.0 (/ (* (* h h) k) 4.0))) 0.0))
(check-sat)
