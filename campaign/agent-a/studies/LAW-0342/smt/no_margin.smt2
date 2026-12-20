; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= h 1.0))
(assert
 (<= x (+ y (* h x))))
(assert
 (let ((?x148 (* 100.0 y)))
 (> x ?x148)))
(assert
 (> y 0.0))
(check-sat)
