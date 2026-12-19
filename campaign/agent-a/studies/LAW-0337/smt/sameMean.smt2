; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (and (distinct a b) true))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x142 (* b y)))
(let ((?x84 (* a x)))
(= ?x84 ?x142))))
(check-sat)
