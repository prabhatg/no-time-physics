; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun x () Real)
(assert
 (> k 0.0))
(assert
 (< k 1.0))
(assert
 (<= x 2.0))
(assert
 (<= (- 2.0 (* k x)) 0.0))
(check-sat)
