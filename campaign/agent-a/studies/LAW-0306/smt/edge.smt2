; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Int)
(declare-fun n () Int)
(declare-fun m () Int)
(declare-fun b () Int)
(assert
 (= n k))
(assert
 (let ((?x50 (* k k)))
 (= m ?x50)))
(assert
 (= b (- m (* n n))))
(assert
 (>= k 0))
(assert
 (>= b (+ (* 2 n) 1)))
(check-sat)
