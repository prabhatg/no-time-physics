; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x121 (* x a)))
 (= ?x121 b)))
(assert
 (let ((?x138 (* y a)))
 (= ?x138 b)))
(assert
 (> a 0.0))
(assert
 (and (distinct x y) true))
(check-sat)
