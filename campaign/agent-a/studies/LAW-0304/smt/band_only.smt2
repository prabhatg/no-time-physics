; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x (/ 1129.0 1000.0)))
(assert
 (> y (/ 527.0 500.0)))
(assert
 (< y (/ 1087.0 1000.0)))
(assert
 (> x y))
(check-sat)
