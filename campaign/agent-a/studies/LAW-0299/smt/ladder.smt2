; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(assert
 (>= n 1))
(assert
 (<= n 8))
(assert
 (<= (* (* (* n (- 13 n)) (- 9 n)) (+ n 4)) 0))
(check-sat)
