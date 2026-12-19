; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(declare-fun p () Real)
(declare-fun y () Real)
(assert
 (= h 1.0))
(assert
 (= (+ x (* h q)) 1.0))
(assert
 (= (+ y (* h p)) 1.0))
(assert
 (and (distinct p q) true))
(assert
 (= p 0.0))
(assert
 (= (/ 1.0 5.0) q))
(assert
 (and (distinct x y) true))
(check-sat)
