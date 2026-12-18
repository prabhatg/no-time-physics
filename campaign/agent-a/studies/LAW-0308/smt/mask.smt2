; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (= (* a (- x a)) 0.0))
(assert
 (and (distinct a 0.0) true))
(assert
 (and (distinct a x) true))
(check-sat)
