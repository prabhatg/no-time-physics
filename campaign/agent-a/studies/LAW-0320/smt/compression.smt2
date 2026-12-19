; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= (/ 1.0 2.0) a))
(assert
 (= (/ 1.0 3.0) b))
(assert
 (= (/ 1.0 4.0) c))
(assert
 (= (/ 5.0 12.0) d))
(assert
 (= (+ a c) (+ b d)))
(assert
 (and (distinct a b) true))
(check-sat)
