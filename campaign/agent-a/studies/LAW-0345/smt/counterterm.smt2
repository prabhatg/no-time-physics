; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 1.0))
(assert
 (= y 0.0))
(assert
 (= z 3.0))
(assert
 (= (+ a x) z))
(assert
 (= (+ b y) z))
(assert
 (and (distinct a b) true))
(check-sat)
