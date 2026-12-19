; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun t () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (> x 0.0))
(assert
 (>= t 0.0))
(assert
 (= (* t x) 1.0))
(assert
 (= p x))
(assert
 (= q t))
(assert
 (let ((?x56 (* p q)))
(and (distinct ?x56 1.0) true)))
(check-sat)
