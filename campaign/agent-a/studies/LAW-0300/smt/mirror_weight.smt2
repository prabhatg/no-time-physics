; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(assert
 (> x 0.0))
(assert
 (<= x 1.0))
(assert
 (> y 0.0))
(assert
 (let ((?x36 (* x y)))
 (= p ?x36)))
(assert
 (= p 0.0))
(check-sat)
