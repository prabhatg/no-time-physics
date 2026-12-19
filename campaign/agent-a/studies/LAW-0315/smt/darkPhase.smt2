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
 (= a 1.0))
(assert
 (= c 0.0))
(assert
 (= d 1.0))
(check-sat)
