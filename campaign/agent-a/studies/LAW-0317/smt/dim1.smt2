; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(assert
 (>= i 2))
(assert
 (let ((?x2369 (^ i 2)))
(= (^ i 1) ?x2369)))
(check-sat)
