; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(assert
 (= r 1.0))
(assert
 (= p 1.0))
(assert
 (= q 2.0))
(assert
 (= x 1.0))
(assert
 (let ((?x41 (+ (+ x p) q)))
(and (distinct (+ ?x41 r) ?x41) true)))
(check-sat)
