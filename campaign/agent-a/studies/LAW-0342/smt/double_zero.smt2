; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (> t 0.0))
(assert
 (and (distinct x t) true))
(assert
 (< a 0.0))
(assert
 (>= (* a (^ (- x t) 2.0)) 0.0))
(check-sat)
