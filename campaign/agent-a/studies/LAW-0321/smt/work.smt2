; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (let ((?x74 (+ x b)))
(and (distinct (+ y (- (+ b x) y)) ?x74) true)))
(check-sat)
