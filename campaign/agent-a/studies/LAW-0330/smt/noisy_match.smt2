; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun x () Real)
(assert
 (= (/ 39.0 25.0) d))
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= c 3.0))
(assert
 (= x d))
(assert
 (= (* (* (+ a d) (+ b d)) (+ c d)) (* (* (+ a x) (+ b x)) (+ c x))))
(check-sat)
