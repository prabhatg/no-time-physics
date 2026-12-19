; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= a 1.0))
(assert
 (= b (- 1.0)))
(assert
 (= c 0.0))
(assert
 (= d 0.0))
(assert
 (= (+ a b) (+ c d)))
(assert
 (and (distinct (+ (* a a) (* b b)) (+ (* c c) (* d d))) true))
(check-sat)
