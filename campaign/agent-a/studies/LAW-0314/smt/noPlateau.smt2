; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x23 (* x y)))
 (= p ?x23)))
(assert
 (= q (* (* 2.0 x) y)))
(assert
 (= p q))
(check-sat)
