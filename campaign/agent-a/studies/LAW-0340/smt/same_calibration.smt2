; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(assert
 (= (/ 1.0 4.0) c))
(assert
 (= (+ 1.0 (* c 0.0)) 1.0))
(assert
 (= (+ 1.0 (* c 0.0)) 1.0))
(assert
 (let ((?x36 (+ 2.0 (* 4.0 c))))
(and (distinct ?x36 2.0) true)))
(check-sat)
