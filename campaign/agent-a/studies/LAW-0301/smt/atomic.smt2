; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Int)
(declare-fun j () Int)
(assert
 (>= k 0))
(assert
 (<= k 15))
(assert
 (let ((?x27 (mod k 2)))
 (>= j ?x27)))
(assert
 (> (- (* k (+ k 18)) (* 9 (mod k 2))) 486))
(check-sat)
