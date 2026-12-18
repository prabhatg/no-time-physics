; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun k () Real)
(declare-fun e () Real)
(declare-fun b () Real)
(assert
 (= r 4.0))
(assert
 (= k (/ 1539.0 200.0)))
(assert
 (= e (/ 879.0 250000.0)))
(assert
 (> b 0.0))
(assert
 (let ((?x41 (* 2.0 e)))
(= ?x41 (* (* (* k b) r) r))))
(check-sat)
