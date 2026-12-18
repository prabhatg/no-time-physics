; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= a 1.0))
(assert
 (= b 0.0))
(assert
 (= c 2.0))
(assert
 (= d 1.0))
(assert
 (= a (/ (+ b c) 2.0)))
(assert
 (= d (- (/ (+ (* b b) (* c c)) 2.0) (* a a))))
(check-sat)
