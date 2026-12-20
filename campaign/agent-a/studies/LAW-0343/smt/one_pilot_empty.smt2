; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 0.0))
(assert
 (= x 3.0))
(assert
 (= y (- 1.0 (/ x 2.0))))
(assert
 (< y 0.0))
(check-sat)
