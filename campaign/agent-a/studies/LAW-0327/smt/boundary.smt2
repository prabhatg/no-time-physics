; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> h 0.0))
(assert
 (= (+ x (* h q)) 1.0))
(assert
 (= (+ y (* h q)) 1.0))
(assert
 (and (distinct x y) true))
(check-sat)
