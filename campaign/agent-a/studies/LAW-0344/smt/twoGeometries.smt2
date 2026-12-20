; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (and (distinct x y) true))
(assert
 (= (+ (* a x) (* 6.0 b)) (+ (* c x) (* 6.0 d))))
(assert
 (= (+ (* a y) (* 6.0 b)) (+ (* c y) (* 6.0 d))))
(assert
 (and (distinct b d) true))
(check-sat)
