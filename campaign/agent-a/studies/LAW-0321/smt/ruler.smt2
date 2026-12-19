; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (let ((?x27 (- (+ (^ (+ x q) 2.0) (^ (- x q) 2.0)) (* (* 2.0 x) x))))
(and (distinct (* a ?x27) (* (* (* 2.0 a) q) q)) true)))
(check-sat)
