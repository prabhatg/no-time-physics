; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun q () Real)
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (= q 0.0))
(assert
 (= (- a b) 0.0))
(assert
 (> (+ (^ (- a q) 2.0) (^ (- b q) 2.0)) 0.0))
(check-sat)
