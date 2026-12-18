; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun a () Real)
(assert
 (>= t 0.0))
(assert
 (<= t 12.0))
(assert
 (>= a 0.0))
(assert
 (< a (/ 1.0 4.0)))
(assert
 (>= (* a t) 3.0))
(check-sat)
