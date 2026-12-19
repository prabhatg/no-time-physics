; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun t () Real)
(declare-fun a () Real)
(assert
 (> k 0.0))
(assert
 (= t 0.0))
(assert
 (> a 0.0))
(assert
 (< (- k a) 0.0))
(check-sat)
