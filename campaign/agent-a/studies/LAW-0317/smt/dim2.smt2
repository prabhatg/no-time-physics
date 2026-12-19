; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(assert
 (>= i 2))
(assert
 (let ((?x2345 (^ i 3)))
(let ((?x2369 (^ i 2)))
(= ?x2369 ?x2345))))
(check-sat)
