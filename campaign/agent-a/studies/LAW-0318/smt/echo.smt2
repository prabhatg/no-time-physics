; benchmark generated from python API
(set-info :status unknown)
(declare-fun f () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (let ((?x368 (- (+ (^ (+ x f) 2.0) (^ (- x f) 2.0)) (* (* 2.0 x) x))))
(and (distinct (* a ?x368) (* (* (* 2.0 a) f) f)) true)))
(check-sat)
