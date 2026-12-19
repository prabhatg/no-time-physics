; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (or (= a c) (= b d)))
(assert
 (= a 1.0))
(assert
 (= b 0.0))
(assert
 (= c 0.0))
(assert
 (= d 1.0))
(check-sat)
