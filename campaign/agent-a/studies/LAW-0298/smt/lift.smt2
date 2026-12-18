; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(assert
 (= n 16))
(assert
 (= (mod (* n 1122) 192) 0))
(check-sat)
