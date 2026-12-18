; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun h () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> d 0.0))
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (>= h 0.0))
(assert
 (let ((?x31 (* b x)))
 (let ((?x82 (* a y)))
 (= ?x82 ?x31))))
(assert
 (= (* (* 12.0 x) h) (* (* a a) d)))
(assert
 (= y 0.0))
(check-sat)
