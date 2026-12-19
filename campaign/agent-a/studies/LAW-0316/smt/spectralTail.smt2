; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun t () Real)
(declare-fun a () Real)
(assert
 (>= b 0.0))
(assert
 (>= t 0.0))
(assert
 (>= (+ b t) a))
(assert
 (>= a t))
(assert
 (let ((?x329 (* b b)))
(< ?x329 (^ (- a t) 2.0))))
(check-sat)
