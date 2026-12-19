; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(assert
 (>= i 2))
(assert
 (let ((?x2222 (^ i 4)))
(let ((?x2345 (^ i 3)))
(= ?x2345 ?x2222))))
(check-sat)
