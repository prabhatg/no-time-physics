; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun p () Int)
(assert
 (= n 5))
(assert
 (= p (- 5)))
(assert
 (= (mod (+ n p) 4) 0))
(check-sat)
