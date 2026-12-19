; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun h () Real)
(assert
 (> k 0.0))
(assert
 (let ((?x26 (* (* h h) k)))
 (< ?x26 4.0)))
(assert
 (<= (* k (- 1.0 (/ (* (* h h) k) 4.0))) 0.0))
(check-sat)
