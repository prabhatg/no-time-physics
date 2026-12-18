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
 (>= n 4))
(assert
 (>= (+ 3 p) 4))
(assert
 (let ((?x65 (+ n p)))
(< ?x65 5)))
(check-sat)
