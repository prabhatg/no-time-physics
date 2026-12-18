; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(assert
 (= j 4))
(assert
 (= (mod j 32) 0))
(check-sat)
