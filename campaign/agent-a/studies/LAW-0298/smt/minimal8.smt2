; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(assert
 (= (mod (* 30 n) 192) 0))
(assert
 (= (mod (* 5 n) 8) 0))
(assert
 (> n 0))
(assert
 (< n 32))
(check-sat)
