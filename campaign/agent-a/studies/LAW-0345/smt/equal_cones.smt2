; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x124 (* y y)))
 (let ((?x112 (* x x)))
 (= ?x112 ?x124))))
(assert
 (and (distinct x y) true))
(check-sat)
