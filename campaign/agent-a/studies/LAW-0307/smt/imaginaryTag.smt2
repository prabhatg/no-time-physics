; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(assert
 (= a 0.0))
(assert
 (= b 1.0))
(assert
 (= d 0.0))
(assert
 (= (+ (+ (* a a) (* b b)) (* d d)) 1.0))
(check-sat)
