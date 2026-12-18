; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun h () Int)
(assert
 (= n 5))
(assert
 (= h 2))
(assert
 (= (mod (+ (* 2 n) h) 4) 0))
(check-sat)
