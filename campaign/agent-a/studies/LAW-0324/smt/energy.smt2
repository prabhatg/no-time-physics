; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(assert
 (>= b 0.0))
(assert
 (let ((?x46 (/ (+ b (* b b)) (+ 1.0 b))))
(and (distinct ?x46 b) true)))
(check-sat)
