; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (and (distinct q 0.0) true))
(assert
 (= b q))
(assert
 (= c q))
(assert
 (= (+ b c) q))
(check-sat)
