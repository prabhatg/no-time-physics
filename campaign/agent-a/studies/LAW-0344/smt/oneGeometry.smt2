; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (>= a 0.0))
(assert
 (>= c 0.0))
(assert
 (= (+ (* a x) (* 6.0 b)) (+ (* c x) (* 6.0 d))))
(assert
 (and (distinct b d) true))
(check-sat)
