; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun e () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (= p x))
(assert
 (= q y))
(assert
 (= e (+ x y)))
(assert
 (= e (+ p q)))
(check-sat)
