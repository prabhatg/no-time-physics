; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 2.0))
(assert
 (= b 4.0))
(assert
 (= x 3.0))
(assert
 (= y 6.0))
(assert
 (let ((?x162 (* b x)))
 (let ((?x141 (* a y)))
 (= ?x141 ?x162))))
(assert
 (and (distinct a b) true))
(check-sat)
