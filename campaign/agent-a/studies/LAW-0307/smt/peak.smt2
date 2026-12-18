; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun j () Int)
(assert
 (>= n 0))
(assert
 (>= j 0))
(assert
 (let ((?x147 (* 2 n)))
 (<= j ?x147)))
(assert
 (let ((?x94 (^ n 2)))
(> (^ (- j n) 2) ?x94)))
(check-sat)
