; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (< x 1.0))
(assert
 (= (* (* 25.0 x) (- 1.0 x)) 4.0))
(check-sat)
