; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= a 5.0))
(assert
 (= b (- 25.0)))
(assert
 (= c 36.0))
(assert
 (= d (- 16.0)))
(assert
 (and (distinct (+ (+ (+ a b) c) d) 0.0) true))
(check-sat)
