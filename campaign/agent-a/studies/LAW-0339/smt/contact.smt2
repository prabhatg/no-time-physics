; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (and (distinct x 0.0) true))
(assert
 (= y 0.0))
(assert
 (let ((?x58 (+ x y)))
 (and (distinct ?x58 0.0) true)))
(assert
 (= (* y y) 0.0))
(check-sat)
