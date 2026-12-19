; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun x () Real)
(declare-fun p () Real)
(assert
 (> k 0.0))
(assert
 (= k 1.0))
(assert
 (= x 1.0))
(assert
 (< p 0.0))
(assert
 (= (+ (* (* k x) x) p) 0.0))
(check-sat)
