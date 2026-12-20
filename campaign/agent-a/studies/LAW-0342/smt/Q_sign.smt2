; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ (+ (* 8.0 a) (* 4.0 b)) (* 3.0 c)) 8.0))
(assert
 (= (+ (+ a b) c) 0.0))
(assert
 (= (+ (+ (* 8.0 a) (* 12.0 b)) (* 15.0 c)) 0.0))
(assert
 (<= (+ (+ a (* 2.0 b)) (* 3.0 c)) 0.0))
(check-sat)
