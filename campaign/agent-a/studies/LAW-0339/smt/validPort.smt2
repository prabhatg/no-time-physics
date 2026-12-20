; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x (- 1.0)))
(assert
 (<= x 1.0))
(assert
 (or (< (/ (- 1.0 x) 2.0) 0.0) (> (/ (- 1.0 x) 2.0) 1.0)))
(check-sat)
