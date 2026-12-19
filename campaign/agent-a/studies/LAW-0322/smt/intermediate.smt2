; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun k () Real)
(assert
 (= k (- (* (* 2.0 x) x) 1.0)))
(assert
 (let ((?x1265 (* x x)))
(and (distinct ?x1265 (/ (+ 1.0 k) 2.0)) true)))
(check-sat)
