; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> t 0.0))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (= (* a (+ x y)) x))
(assert
 (let ((?x617 (* t x)))
 (= (* b (+ ?x617 (* t y))) ?x617)))
(assert
 (and (distinct a b) true))
(check-sat)
