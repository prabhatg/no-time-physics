; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun q () Real)
(assert
 (= x 1.0))
(assert
 (> q 0.0))
(assert
 (let ((?x120 (* q x)))
 (= (* (* 2.0 q) (/ x 2.0)) ?x120)))
(assert
 (let ((?x132 (/ x 2.0)))
(and (distinct x ?x132) true)))
(check-sat)
