; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (let ((?x58 (* 2.0 a)))
(let ((?x57 (- (+ (^ (+ x 1.0) 2.0) (^ (- x 1.0) 2.0)) (* (* 2.0 x) x))))
(and (distinct (* a ?x57) ?x58) true))))
(check-sat)
