; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(assert
 (= (mod (* 126 n) 384) 0))
(assert
 (= (mod (* 9 n) 16) 0))
(assert
 (> n 0))
(assert
 (< n 64))
(check-sat)
