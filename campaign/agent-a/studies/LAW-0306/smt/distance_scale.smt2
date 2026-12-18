; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> a 0.0))
(assert
 (> c 0.0))
(assert
 (and (distinct x y) true))
(assert
 (let ((?x144 (* x c)))
(= ?x144 (* y a))))
(check-sat)
