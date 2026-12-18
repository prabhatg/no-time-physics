; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun m () Int)
(declare-fun k () Int)
(declare-fun q () Int)
(assert
 (= n 4))
(assert
 (= m 4))
(assert
 (= k 1))
(assert
 (= q 2))
(assert
 (let ((?x126 (* m q)))
(let ((?x146 (* n k)))
(and (distinct ?x146 ?x126) true))))
(check-sat)
