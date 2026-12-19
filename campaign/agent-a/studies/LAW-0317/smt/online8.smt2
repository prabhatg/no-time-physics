; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (<= i 8))
(assert
 (>= j 9))
(assert
 (= i j))
(check-sat)
