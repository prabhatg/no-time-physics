; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (= (+ (* a a) (* b b)) 1.0))
(assert
 (>= c 0.0))
(assert
 (>= d 0.0))
(assert
 (= (+ (* c c) (* d d)) 1.0))
(assert
 (> (+ (* a c) (* b d)) 1.0))
(check-sat)
