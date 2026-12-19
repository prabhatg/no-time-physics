; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (<= i 2))
(assert
 (>= j 3))
(assert
 (= i j))
(check-sat)
