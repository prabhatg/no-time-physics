; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Int)
(declare-fun n () Int)
(assert
 (= (+ (^ (+ n 2) 2) (to_real b)) (to_real (+ (* n n) b))))
(assert
 (>= b 0))
(check-sat)
