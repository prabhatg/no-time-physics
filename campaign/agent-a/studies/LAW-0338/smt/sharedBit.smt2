; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= z 3.0))
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= c 4.0))
(assert
 (= d 8.0))
(assert
 (and (distinct (* (+ 1.0 a) (^ (+ 1.0 c) 3.0)) (* (^ (+ 1.0 b) 3.0) (+ 1.0 d))) true))
(check-sat)
