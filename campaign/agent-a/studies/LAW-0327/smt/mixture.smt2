; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun z () Real)
(declare-fun u () Real)
(assert
 (and (distinct x y) true))
(assert
 (> z 0.0))
(assert
 (> u 0.0))
(assert
 (< u 1.0))
(assert
 (= (* z (+ (* (* u x) x) (* (* (- 1.0 u) y) y))) (* z (^ (+ (* u x) (* (- 1.0 u) y)) 2.0))))
(check-sat)
