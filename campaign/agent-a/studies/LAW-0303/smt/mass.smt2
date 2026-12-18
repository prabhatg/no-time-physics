; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (> x 0.0))
(assert
 (= (* (* x x) a) 1.0))
(assert
 (let ((?x22 (/ 1.0 x)))
(and (distinct (* x a) ?x22) true)))
(check-sat)
