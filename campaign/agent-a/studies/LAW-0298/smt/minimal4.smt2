; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(assert
 (= (mod (* 6 n) 96) 0))
(assert
 (= (mod (* 3 n) 4) 0))
(assert
 (> n 0))
(assert
 (< n 16))
(check-sat)
