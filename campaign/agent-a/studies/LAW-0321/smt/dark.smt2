; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= x y))
(assert
 (> y 0.0))
(assert
 (let ((?x86 (* 5.0 x)))
(>= ?x86 (* 27.0 y))))
(check-sat)
