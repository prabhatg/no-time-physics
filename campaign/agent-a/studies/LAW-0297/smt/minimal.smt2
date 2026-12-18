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
 (let ((?x22 (+ n p)))
(< ?x22 3)))
(check-sat)
