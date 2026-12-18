; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Int)
(declare-fun m () Int)
(declare-fun n () Int)
(declare-fun k () Int)
(assert
 (>= b 0))
(assert
 (= (+ (* n n) b) m))
(assert
 (>= m 0))
(assert
 (let ((?x55 (to_real m)))
 (< ?x55 (^ (+ k 1) 2))))
(assert
 (>= k 0))
(assert
 (> n k))
(check-sat)
