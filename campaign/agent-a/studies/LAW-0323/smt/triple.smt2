; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(assert
 (let ((?x101 (- (* (+ 1.0 (/ 1.0 4.0)) (+ (+ 1.0 (/ 1.0 4.0)) (* c c))) (/ (* c c) 4.0))))
(and (distinct ?x101 (+ (+ (+ 1.0 (/ 1.0 2.0)) (* c c)) (/ 1.0 16.0))) true)))
(check-sat)
