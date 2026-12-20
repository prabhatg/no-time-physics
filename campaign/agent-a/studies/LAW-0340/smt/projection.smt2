; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x53 (^ (- (ite (> x 0.0) x 0.0) (ite (> y 0.0) y 0.0)) 2.0)))
(> ?x53 (^ (- x y) 2.0))))
(check-sat)
