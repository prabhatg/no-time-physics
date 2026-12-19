; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun w () Real)
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (>= w x))
(assert
 (> (ite (< y x) y x) (ite (< y w) y w)))
(check-sat)
