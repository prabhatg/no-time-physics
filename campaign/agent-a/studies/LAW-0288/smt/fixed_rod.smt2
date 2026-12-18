; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x59 (* x y)))
(and (distinct ?x59 (* (* 3.0 x) (/ y 3.0))) true)))
(check-sat)
