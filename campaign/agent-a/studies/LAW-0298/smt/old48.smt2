; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(assert
 (= n 48))
(assert
 (= (mod (* n 510) 768) 0))
(check-sat)
