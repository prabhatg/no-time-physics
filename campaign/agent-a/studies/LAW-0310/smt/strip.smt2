; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun p () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> r 0.0))
(assert
 (> p 0.0))
(assert
 (= (* (* x p) r) (* p y)))
(assert
 (let ((?x139 (* x r)))
(and (distinct ?x139 y) true)))
(check-sat)
