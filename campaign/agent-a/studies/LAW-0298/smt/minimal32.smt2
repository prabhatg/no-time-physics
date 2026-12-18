; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(assert
 (= (mod (* 510 n) 768) 0))
(assert
 (= (mod (* 17 n) 32) 0))
(assert
 (> n 0))
(assert
 (< n 128))
(check-sat)
