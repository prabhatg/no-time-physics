; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (and (distinct x y) true))
(assert
 (= (^ (- 1.0 (* 6.0 x)) 3.0) (^ (- 1.0 (* 6.0 y)) 3.0)))
(check-sat)
