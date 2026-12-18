; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun p () Int)
(assert
 (>= n 0))
(assert
 (>= p 0))
(assert
 (= (mod (- (+ 45 n) p) 16) 0))
(assert
 (= (+ n p) 3))
(assert
 (or (and (distinct n 3) true) (and (distinct p 0) true)))
(check-sat)
