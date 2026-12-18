; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= a 2.0))
(assert
 (= b 3.0))
(assert
 (= c 4.0))
(assert
 (< (* (* (- b a) c) c) (* (* (- c a) b) b)))
(check-sat)
