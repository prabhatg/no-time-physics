; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun c () Real)
(assert
 (= (+ x y) 1.0))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> c 0.0))
(assert
 (< c 1.0))
(assert
 (and (distinct (+ x (* c y)) 1.0) true))
(check-sat)
