; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (and (distinct (* (* x a) (* y b)) (* (* x b) (* y a))) true))
(check-sat)
