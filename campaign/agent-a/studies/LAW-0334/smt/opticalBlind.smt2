; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= (/ 1.0 2.0) a))
(assert
 (= (/ 1.0 2.0) y))
(assert
 (= z 0.0))
(assert
 (= (/ 7.0 8.0) b))
(assert
 (= c 0.0))
(assert
 (= (/ 1.0 8.0) d))
(assert
 (= (+ (+ a y) z) (+ (+ b c) d)))
(assert
 (= (+ (* 4.0 a) (* 3.0 y)) (+ (* 4.0 b) (* 3.0 c))))
(assert
 (and (distinct a b) true))
(check-sat)
