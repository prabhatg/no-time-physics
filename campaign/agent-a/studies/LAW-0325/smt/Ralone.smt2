; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= a 3.0))
(assert
 (= b 6.0))
(assert
 (= (* x b) (* y a)))
(assert
 (and (distinct (* x a) (* y b)) true))
(check-sat)
