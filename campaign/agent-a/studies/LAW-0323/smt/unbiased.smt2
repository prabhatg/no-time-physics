; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 0.0))
(assert
 (let ((?x40 (* x y)))
(and (distinct ?x40 0.0) true)))
(check-sat)
