; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun s () Real)
(assert
 (<= (/ 1.0 4.0) (- (* x y) (* z z))))
(assert
 (> s 0.0))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (= (+ (* (* x s) s) y) s))
(assert
 (or (and (distinct (* (* 2.0 s) x) 1.0) true) (and (distinct z 0.0) true)))
(check-sat)
