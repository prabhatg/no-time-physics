; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(assert
 (= n 5))
(assert
 (= (mod (- (- n 3) 2) 4) 0))
(check-sat)
