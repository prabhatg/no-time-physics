; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (<= i 3))
(assert
 (>= j 4))
(assert
 (= i j))
(check-sat)
