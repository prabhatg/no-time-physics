; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= y 0.0))
(assert
 (= (* (- (* 6.0 x) 1.0) y) (* 2.0 y)))
(assert
 (let ((?x72 (* 2.0 x)))
(and (distinct ?x72 1.0) true)))
(check-sat)
