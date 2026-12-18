; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun j () Int)
(assert
 (= n 5))
(assert
 (= j 2))
(assert
 (= (mod (+ (* 2 n) j) 4) 0))
(check-sat)
