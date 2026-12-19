; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (let ((?x104 (* a a)))
(and (distinct (^ (- (- x a) x) 2.0) ?x104) true)))
(check-sat)
