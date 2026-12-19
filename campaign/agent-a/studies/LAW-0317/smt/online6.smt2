; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (<= i 6))
(assert
 (>= j 7))
(assert
 (= i j))
(check-sat)
