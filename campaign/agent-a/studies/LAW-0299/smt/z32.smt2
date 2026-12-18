; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(assert
 (>= n 1))
(assert
 (<= n 31))
(assert
 (= (mod (* n 4) 32) 0))
(assert
 (let ((?x122 (mod n 8)))
(and (distinct ?x122 0) true)))
(check-sat)
