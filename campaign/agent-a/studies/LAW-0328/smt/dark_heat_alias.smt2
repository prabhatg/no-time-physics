; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(assert
 (> d 0.0))
(assert
 (> a 0.0))
(assert
 (= x (+ (* 2.0 d) a)))
(assert
 (= y (+ (+ d a) b)))
(assert
 (> b 0.0))
(assert
 (= x y))
(assert
 (= b d))
(check-sat)
