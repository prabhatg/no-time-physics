; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun a () Real)
(declare-fun k () Real)
(declare-fun x () Real)
(assert
 (> g 0.0))
(assert
 (> a 0.0))
(assert
 (> k 0.0))
(assert
 (= x 0.0))
(assert
 (<= (+ k (* (* x g) a)) 0.0))
(check-sat)
