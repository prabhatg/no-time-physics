; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (let ((?x149 (^ x 4.0)))
 (= (/ 1.0 16.0) ?x149)))
(assert
 (= y 1.0))
(assert
 (and (distinct x y) true))
(check-sat)
