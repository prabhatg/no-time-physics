; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= y (- 1.0)))
(assert
 (let ((?x105 (* y y)))
 (let ((?x104 (* x x)))
 (= ?x104 ?x105))))
(assert
 (and (distinct x y) true))
(check-sat)
