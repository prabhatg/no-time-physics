; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= a 0.0))
(assert
 (= b 1.0))
(assert
 (= (+ (* x a) 2.0) (+ (* x b) c)))
(assert
 (= (+ (* y a) 2.0) (+ (* y b) d)))
(check-sat)
