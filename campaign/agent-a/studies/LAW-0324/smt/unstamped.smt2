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
 (= x 2.0))
(assert
 (= y 1.0))
(assert
 (let ((?x71 (* b y)))
 (let ((?x29 (* a x)))
 (= ?x29 ?x71))))
(assert
 (and (distinct a b) true))
(check-sat)
