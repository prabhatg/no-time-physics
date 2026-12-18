; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= (* a a) 1.0))
(assert
 (= (* b b) 1.0))
(assert
 (= (* c c) 1.0))
(assert
 (= (* d d) 1.0))
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (= c 1.0))
(assert
 (= d (- 1.0)))
(check-sat)
