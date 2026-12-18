; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun s () Int)
(assert
 (= n 16))
(assert
 (= s (- 16)))
(assert
 (= (mod (* (+ n s) 510) 768) 0))
(assert
 (= (mod (* (+ n s) 17) 32) 0))
(check-sat)
