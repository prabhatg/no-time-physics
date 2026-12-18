; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (< x 1.0))
(assert
 (< y 1.0))
(assert
 (let ((?x95 (* y y)))
 (let ((?x105 (* x x)))
 (= ?x105 ?x95))))
(assert
 (and (distinct x y) true))
(check-sat)
