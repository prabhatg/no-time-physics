; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x (/ 1.0 5.0)))
(assert
 (< x (/ 73.0 200.0)))
(assert
 (> x (/ 179.0 1000.0)))
(assert
 (< x (/ 277.0 1000.0)))
(check-sat)
