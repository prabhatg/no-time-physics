; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (<= x 1.0))
(assert
 (= y (* (* 2.0 x) x)))
(assert
 (let ((?x132 (* 2.0 x)))
(> y ?x132)))
(check-sat)
