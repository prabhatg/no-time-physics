; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= x 0.0))
(assert
 (= y 0.0))
(assert
 (= (/ 8.0 15.0) z))
(assert
 (and (distinct (+ (- (* a x) (* b y)) z) 0.0) true))
(check-sat)
