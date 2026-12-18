; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (<= a 1.0))
(assert
 (<= b 1.0))
(assert
 (= (- (- 6.0 (* 4.0 b)) (* (- 4.0 (* 2.0 b)) a)) 0.0))
(assert
 (or (and (distinct a 1.0) true) (and (distinct b 1.0) true)))
(check-sat)
