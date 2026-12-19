; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (/ 3.0 4.0) x))
(assert
 (= y (- (* (* 2.0 x) x) 1.0)))
(assert
 (> (- (* 2.0 x) y) 1.0))
(check-sat)
