; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(declare-fun e () Real)
(declare-fun q () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (< (* x e) (* (+ x y) p)))
(assert
 (<= (* y e) (* (+ x y) q)))
(assert
 (>= e (+ p q)))
(check-sat)
