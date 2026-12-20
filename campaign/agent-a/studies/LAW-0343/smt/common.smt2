; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (>= c 0.0))
(assert
 (= (+ (+ (* 8.0 a) (* 4.0 b)) (* 3.0 c)) 8.0))
(assert
 (<= (+ (+ a b) c) 0.0))
(check-sat)
