; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(assert
 (>= j 0))
(assert
 (let ((?x27 (* 2 j)))
(let ((?x76 (+ ?x27 (* 2 (mod j 2)))))
(< ?x76 ?x27))))
(check-sat)
