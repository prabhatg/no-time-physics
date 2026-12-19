; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (/ 1.0 12.0) x))
(assert
 (= (/ 23.0 12.0) y))
(assert
 (= (^ (- 1.0 x) 2.0) (^ (- 1.0 y) 2.0)))
(assert
 (and (distinct x y) true))
(check-sat)
