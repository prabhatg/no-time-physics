; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (<= i 4))
(assert
 (>= j 5))
(assert
 (= i j))
(check-sat)
