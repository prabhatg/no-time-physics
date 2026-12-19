; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun a () Real)
(assert
 (> k 0.0))
(assert
 (= a (* k (^ (/ 1.0 3.0) 3.0))))
(assert
 (and (distinct (* a 27.0) k) true))
(check-sat)
