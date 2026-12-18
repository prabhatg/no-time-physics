; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (/ 135.0 256.0) x))
(assert
 (= (* y (- 2.0 x)) x))
(assert
 (< y x))
(check-sat)
