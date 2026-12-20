; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (>= (/ 3.0 10.0) x))
(assert
 (= (* (* (* x x) y) y) 6.0))
(assert
 (> y 0.0))
(assert
 (< y 8.0))
(check-sat)
