; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (let ((?x49 (* b x)))
 (let ((?x51 (* a y)))
 (= ?x51 ?x49))))
(assert
 (and (distinct a b) true))
(check-sat)
