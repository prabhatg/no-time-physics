; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (>= c 0.0))
(assert
 (>= d 0.0))
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (= (+ (+ a b) c) 1.0))
(assert
 (= (+ (+ d x) y) 1.0))
(assert
 (> (+ (+ (* a y) (* c d)) (* b x)) 1.0))
(check-sat)
