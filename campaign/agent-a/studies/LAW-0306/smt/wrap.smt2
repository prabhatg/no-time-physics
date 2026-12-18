; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Int)
(declare-fun n () Int)
(assert
 (>= k 0))
(assert
 (= n k))
(assert
 (= (+ n 1) (- k)))
(check-sat)
