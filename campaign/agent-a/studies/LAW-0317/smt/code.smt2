; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun t () Real)
(declare-fun a () Real)
(assert
 (= r 1.0))
(assert
 (= t 0.0))
(assert
 (= a 1.0))
(assert
 (= (* (* a a) (+ 1.0 r)) 2.0))
(check-sat)
