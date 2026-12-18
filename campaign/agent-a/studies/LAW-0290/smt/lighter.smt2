; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun x () Real)
(declare-fun h () Real)
(declare-fun y () Real)
(assert
 (= a 2.0))
(assert
 (= b 1.0))
(assert
 (= d 3.0))
(assert
 (= x 1.0))
(assert
 (= h 1.0))
(assert
 (let ((?x31 (* b x)))
 (let ((?x82 (* a y)))
 (= ?x82 ?x31))))
(assert
 (= (* (* 12.0 x) h) (* (* a a) d)))
(assert
 (= (* (* (* (* 16.0 y) b) b) b) 8.0))
(check-sat)
