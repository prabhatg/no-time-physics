; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(assert
 (>= j 0))
(assert
 (< j 32))
(assert
 (= (mod (* 4 j) 32) 0))
(assert
 (let ((?x54 (mod j 8)))
(and (distinct ?x54 0) true)))
(check-sat)
