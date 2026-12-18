; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (> x (/ 1129.0 1000.0)))
(assert
 (< y (/ 1087.0 1000.0)))
(assert
 (<= a b))
(assert
 (<= (- x a) (/ 21.0 1000.0)))
(assert
 (<= (- b y) (/ 21.0 1000.0)))
(check-sat)
