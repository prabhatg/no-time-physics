; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Int)
(assert
 (> k 0))
(assert
 (let ((?x23 (+ (- (* (* (* (* 140 k) k) k) k) (* (* 7 k) k)) 2)))
(< ?x23 0)))
(check-sat)
