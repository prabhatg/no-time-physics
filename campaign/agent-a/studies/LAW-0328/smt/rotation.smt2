; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(assert
 (= (- (* a d) (* b c)) 1.0))
(assert
 (< (+ (+ (+ (* a a) (* b b)) (* c c)) (* d d)) 2.0))
(check-sat)
