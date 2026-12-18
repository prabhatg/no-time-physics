; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x115 (+ (- (- c (* (* 2.0 x) y)) (* (* 2.0 y) x)) (* (* 4.0 x) y))))
(and (distinct ?x115 c) true)))
(check-sat)
