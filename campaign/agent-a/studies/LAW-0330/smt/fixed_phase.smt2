; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> u 0.0))
(assert
 (and (distinct x y) true))
(assert
 (= (* (- 1.0 (* 6.0 x)) u) (* (- 1.0 (* 6.0 y)) u)))
(check-sat)
