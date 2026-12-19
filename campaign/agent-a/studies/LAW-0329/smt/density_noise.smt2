; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> a 0.0))
(assert
 (let ((?x48 (* a a)))
 (= x ?x48)))
(assert
 (= y (^ (* 2.0 a) 2.0)))
(assert
 (let ((?x39 (* 4.0 x)))
(and (distinct y ?x39) true)))
(check-sat)
