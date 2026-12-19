; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (> x 0.0))
(assert
 (= y (/ (* (* x x) 2.0) 2.0)))
(assert
 (= z (/ (* (* x x) 0.0) 2.0)))
(assert
 (= y z))
(check-sat)
