; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (= (+ x (* a x)) y))
(assert
 (= (+ (+ y (* b y)) (* a x)) 1.0))
(assert
 (or (<= x 0.0) (<= y 0.0)))
(check-sat)
