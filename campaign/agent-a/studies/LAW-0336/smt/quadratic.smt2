; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ (+ (* 4.0 a) (* 6.0 b)) (* 9.0 c)) 4.0))
(assert
 (= (+ (+ a (* 2.0 b)) (* 4.0 c)) 0.0))
(assert
 (= (+ b (* 4.0 c)) 0.0))
(assert
 (or (and (distinct a 16.0) true) (and (distinct b (- 16.0)) true) (and (distinct c 4.0) true)))
(check-sat)
