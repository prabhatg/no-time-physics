; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x53 (* 5.0 d)))
 (= (+ (+ (+ (* 16.0 a) (* 8.0 b)) (* 6.0 c)) ?x53) 16.0)))
(assert
 (= (+ (+ (+ a b) c) d) 0.0))
(assert
 (let ((?x46 (* 35.0 d)))
 (= (+ (+ (+ (* 16.0 a) (* 24.0 b)) (* 30.0 c)) ?x46) 0.0)))
(assert
 (= (+ (+ (+ a (* 2.0 b)) (* 3.0 c)) (* 4.0 d)) (- 1.0)))
(assert
 (or (and (distinct a 5.0) true) (and (distinct b (- 25.0)) true) (and (distinct c 36.0) true) (and (distinct d (- 16.0)) true)))
(check-sat)
