; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun r () Int)
(assert
 (>= j 0))
(assert
 (>= r j))
(assert
 (<= r 32))
(assert
 (> (* (- r j) (+ j 1)) 272))
(check-sat)
