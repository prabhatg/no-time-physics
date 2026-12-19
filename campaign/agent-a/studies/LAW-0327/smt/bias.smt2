; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= x 1.0))
(assert
 (= (* 100.0 y) 98.0))
(assert
 (let ((?x78 (* b y)))
 (let ((?x191 (* a x)))
 (= ?x191 ?x78))))
(assert
 (= b 1.0))
(assert
 (and (distinct b a) true))
(check-sat)
