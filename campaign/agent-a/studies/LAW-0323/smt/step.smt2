; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> z 0.0))
(assert
 (let ((?x111 (/ x z)))
(and (distinct (/ (* (/ x y) y) z) ?x111) true)))
(check-sat)
