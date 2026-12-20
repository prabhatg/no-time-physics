; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (= a 0.0))
(assert
 (= b 1.0))
(assert
 (and (distinct (* x (+ (* 2.0 a) 1.0)) (* y (+ (* 2.0 b) 1.0))) true))
(check-sat)
