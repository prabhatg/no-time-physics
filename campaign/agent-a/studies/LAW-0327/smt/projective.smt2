; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (- (* a d) (* b c)) 1.0))
(assert
 (= (* (+ (* a x) b) (+ (* c y) d)) (* (+ (* a y) b) (+ (* c x) d))))
(assert
 (and (distinct x y) true))
(check-sat)
