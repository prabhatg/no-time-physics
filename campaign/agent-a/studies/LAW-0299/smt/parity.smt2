; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(assert
 (>= j 0))
(assert
 (let ((?x27 (* 2 j)))
(> (- (+ ?x27 (* 2 (- 1 (mod j 2)))) 2) ?x27)))
(check-sat)
