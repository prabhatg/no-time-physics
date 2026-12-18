; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun r () Int)
(declare-fun j () Int)
(assert
 (>= n 0))
(assert
 (>= r 0))
(assert
 (= (+ j n) (+ j r)))
(assert
 (and (distinct n r) true))
(check-sat)
