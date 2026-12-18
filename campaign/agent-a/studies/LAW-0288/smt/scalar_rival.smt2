; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun n () Real)
(declare-fun t () Real)
(assert
 (= m 1.0))
(assert
 (= n 2.0))
(assert
 (= t 4.0))
(assert
 (let ((?x73 (/ m t)))
(and (distinct (+ ?x73 (/ (* n n) t)) ?x73) true)))
(check-sat)
