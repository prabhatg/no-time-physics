; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= a 2.0))
(assert
 (= b 2.0))
(assert
 (= c a))
(assert
 (let ((?x99 (* (/ 6.0 5.0) b)))
 (= d ?x99)))
(assert
 (= c a))
(assert
 (and (distinct d b) true))
(check-sat)
