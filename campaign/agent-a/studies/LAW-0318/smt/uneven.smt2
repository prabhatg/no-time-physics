; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= x 0.0))
(assert
 (= p 1.0))
(assert
 (= q 1.0))
(assert
 (let ((?x457 (* p q)))
(and (distinct (- (* x x) (^ (- x q) 2.0)) ?x457) true)))
(check-sat)
