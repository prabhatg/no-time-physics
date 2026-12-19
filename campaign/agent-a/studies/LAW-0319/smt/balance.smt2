; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun x () Real)
(assert
 (let ((?x94 (- (+ (^ (+ x (/ 1.0 2.0)) 2.0) (^ (- x (/ 1.0 2.0)) 2.0)) (* (* 2.0 x) x))))
(and (distinct (* b ?x94) (/ b 2.0)) true)))
(check-sat)
