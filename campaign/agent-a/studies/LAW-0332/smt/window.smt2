; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun w () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (< k 0.0))
(assert
 (> w 0.0))
(assert
 (let ((?x75 (+ k w)))
 (> ?x75 0.0)))
(assert
 (= a 0.0))
(assert
 (= b 1.0))
(assert
 (< (+ k (* (* a a) w)) 0.0))
(assert
 (> (+ k (* (* b b) w)) 0.0))
(check-sat)
