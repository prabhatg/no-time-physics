; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(assert
 (= (mod n 4) 2))
(assert
 (= (mod (+ n 10) 4) 0))
(assert
 (= n 2))
(check-sat)
