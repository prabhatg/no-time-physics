; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= a 0.0))
(assert
 (and (distinct x y) true))
(assert
 (= (* a (- 1.0 (* 6.0 x))) (* a (- 1.0 (* 6.0 y)))))
(check-sat)
