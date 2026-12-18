; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Int)
(declare-fun b () Int)
(declare-fun a () Int)
(declare-fun d () Int)
(assert
 (= (+ (+ (* 3 a) (* 4 b)) (* 5 c)) 0))
(assert
 (= (- (- (* 4 a) (* 3 b)) (* 5 d)) 0))
(assert
 (and (distinct (- (+ (* 5 a) (* 3 c)) (* 4 d)) 0) true))
(check-sat)
