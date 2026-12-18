; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun a () Real)
(assert
 (= (/ 1.0 4.0) d))
(assert
 (= a (+ (/ 1.0 4.0) d)))
(assert
 (= (/ 1.0 2.0) a))
(check-sat)
