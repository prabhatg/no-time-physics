; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x67 (* a x)))
 (= ?x67 (* t x))))
(assert
 (let ((?x70 (* b y)))
 (= ?x70 (* t y))))
(assert
 (and (distinct a b) true))
(check-sat)
