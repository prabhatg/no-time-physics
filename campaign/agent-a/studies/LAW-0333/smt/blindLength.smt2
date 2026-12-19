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
 (let ((?x83 (* (/ 6.0 5.0) a)))
 (= c ?x83)))
(assert
 (= d b))
(assert
 (and (distinct c a) true))
(check-sat)
