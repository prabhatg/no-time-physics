; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Int)
(assert
 (let ((?x24 (^ x 3)))
 (let ((?x123 (+ (- 125.0) ?x24)))
 (and (distinct ?x123 0.0) true))))
(assert
 (= x 5))
(check-sat)
