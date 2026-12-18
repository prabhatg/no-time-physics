; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (= (+ a b) 2.0))
(assert
 (= (+ c d) 2.0))
(assert
 (= a 2.0))
(assert
 (= b 0.0))
(assert
 (= c 1.0))
(assert
 (= d 1.0))
(assert
 (and (distinct (+ (* a a) (* b b)) (+ (* c c) (* d d))) true))
(check-sat)
