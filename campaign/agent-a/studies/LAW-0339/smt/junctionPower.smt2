; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun t () Real)
(declare-fun u () Real)
(declare-fun w () Real)
(assert
 (let ((?x7881 (* 2.0 y)))
 (>= x ?x7881)))
(assert
 (let ((?x7881 (* 2.0 y)))
 (>= t ?x7881)))
(assert
 (let ((?x7881 (* 2.0 y)))
 (>= u ?x7881)))
(assert
 (>= w 3.0))
(assert
 (< (+ (+ (+ x t) u) w) (+ (* 6.0 y) 3.0)))
(check-sat)
