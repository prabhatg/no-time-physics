; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x87 (* b b)))
 (let ((?x65 (* a a)))
 (= ?x65 ?x87))))
(assert
 (let ((?x135 (^ b 3.0)))
 (let ((?x141 (^ a 3.0)))
 (= ?x141 ?x135))))
(assert
 (and (distinct a b) true))
(check-sat)
