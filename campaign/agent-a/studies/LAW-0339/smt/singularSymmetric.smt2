; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= x 2.0))
(assert
 (= (- 1.0 (/ (* x x) 4.0)) 0.0))
(assert
 (> (+ 1.0 (/ (* x x) 4.0)) 0.0))
(check-sat)
