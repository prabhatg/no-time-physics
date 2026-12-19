; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x1396 (+ (^ (- (* x x) (* y y)) 2.0) (^ (* (* 2.0 x) y) 2.0))))
(and (distinct ?x1396 (^ (+ (* x x) (* y y)) 2.0)) true)))
(check-sat)
