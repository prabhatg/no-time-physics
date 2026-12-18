; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (= (+ (* a a) (* b b)) 1.0))
(assert
 (= (+ (* c c) (* d d)) 1.0))
(assert
 (= (+ (^ (- a c) 2.0) (^ (- b d) 2.0)) 0.0))
(assert
 (or (and (distinct a c) true) (and (distinct b d) true)))
(check-sat)
